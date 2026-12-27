// Ochre Pages: give light pages that Chrome darkens Ochre's slate.
//
// Chrome's Auto Dark Mode (chrome://flags/#enable-force-dark) draws light
// pages near-black but still reports their light colors.  Each near-white,
// near-neutral surface on such a page is moved to the slate, keeping its
// offset from the page background so cards and sidebars stay visible.  Text,
// images, controls and colored surfaces are left alone, and nothing leaves
// the page.
//
// Pages that are already dark by themselves keep their own colors, and
// without Auto Dark Mode nothing is painted.

(() => {
  "use strict";

  const DARK_MAX = 48;       // brightest channel of a near-black surface
  const NEUTRAL_MAX = 24;    // widest channel spread that still looks gray
  const LIGHT_MIN = 220;     // darkest channel of a near-white surface
  const ALPHA_MIN = 0.7;     // below this it is a scrim or a shade
  const SLICE_MS = 8;        // work per turn, to keep the page responsive
  const SKIP = "a,button,input,select,textarea,option,img,picture,video,canvas,svg,svg *," +
    "iframe,embed,object,script,style,link,meta,head,head *," +
    "[role=button],[role=menuitem],[role=option],[role=tab],[role=slider],[role=progressbar]";
  const WATCH = {
    subtree: true, childList: true, attributes: true,
    attributeFilter: ["class", "style", "data-theme", "data-color-mode", "data-bs-theme"],
  };

  const top = window === window.top;
  const host = siteHost();
  const painted = new Map();  // element -> its inline color before ours
  const roots = new Set();
  const queue = new Set();
  let on = false, base = null, blank = null, autoDark = false, pageScheme = "", scheduled = false, rescanTimer = 0;

  // Reloading or removing the extension cuts off the copy in open tabs, and
  // its next Chrome call would throw.
  const alive = () => Boolean(chrome.runtime?.id);

  // Frames follow the switch of the page that holds them.
  function siteHost() {
    if (top) return location.hostname;
    const list = location.ancestorOrigins;
    try { return new URL(list[list.length - 1]).hostname; } catch { return location.hostname; }
  }

  function parse(css) {
    const m = /^rgba?\(([\d.]+), ([\d.]+), ([\d.]+)(?:, ([\d.]+))?\)$/.exec(css);
    return m && { rgb: [+m[1], +m[2], +m[3]], a: m[4] === undefined ? 1 : +m[4] };
  }

  // A surface that Auto Dark Mode, not the page, made near-black.
  function darkened(c) {
    const hi = Math.max(...c.rgb);
    return c.auto && c.a >= ALPHA_MIN && hi <= DARK_MAX && hi - Math.min(...c.rgb) <= NEUTRAL_MAX;
  }

  const mean = (rgb) => (rgb[0] + rgb[1] + rgb[2]) / 3;

  function slate(c) {
    const shift = mean(c.rgb) - mean(base);
    const rgb = OCHRE.bg.map((v, i) => Math.round(Math.max(OCHRE.deep[i], v + shift)));
    return c.a < 1 ? `rgba(${rgb.join(", ")}, ${c.a})` : `rgb(${rgb.join(", ")})`;
  }

  function restore(el) {
    const old = painted.get(el);
    if (!old) return;
    painted.delete(el);
    // Leave the element alone if the page has set its own color since.
    if (el.style.getPropertyValue("background-color") !== old.now) return;
    if (old.value) el.style.setProperty("background-color", old.value, old.priority);
    else el.style.removeProperty("background-color");
    if (!el.getAttribute("style")) el.removeAttribute("style");
  }

  // Run fn with the element's transitions paused.  Otherwise repainting
  // would fade, and reading would give a color between ours and the page's.
  function still(el, fn) {
    const value = el.style.getPropertyValue("transition");
    const priority = el.style.getPropertyPriority("transition");
    el.style.setProperty("transition", "none", "important");
    const result = fn();
    getComputedStyle(el).backgroundColor;   // apply it before resuming
    if (value) el.style.setProperty("transition", value, priority);
    else el.style.removeProperty("transition");
    if (!el.getAttribute("style")) el.removeAttribute("style");
    return result;
  }

  // An element's background as drawn, which Auto Dark Mode may have changed.
  function read(el) {
    const style = getComputedStyle(el);
    const c = parse(style.backgroundColor);
    if (!autoDark || !c || !c.a || Math.min(...c.rgb) < LIGHT_MIN) return c;
    if (optsOut(style)) return c;
    // Measured: white is drawn as 18, and #F4F4F4 as 35.
    return { rgb: c.rgb.map((v) => 18 + (255 - v) * 1.55), a: c.a, auto: true };
  }

  // Auto Dark Mode leaves pages and elements with these schemes alone.
  function optsOut(style) {
    return /dark|only/.test(style.colorScheme === "normal" ? pageScheme : style.colorScheme);
  }

  // Auto Dark Mode turns even a light page's default background dark.
  function detectAutoDark() {
    const c = canvasColor("light");
    autoDark = Boolean(c) && c.rgb[0] < 128;
    pageScheme = document.querySelector("meta[name=color-scheme]")?.content ?? "";
  }

  // The page's own background color, without ours.
  function original(el) {
    return painted.has(el) ? still(el, () => { restore(el); return read(el); }) : read(el);
  }

  function set(el, color) {
    const old = {
      value: el.style.getPropertyValue("background-color"),
      priority: el.style.getPropertyPriority("background-color"),
    };
    el.style.setProperty("background-color", color, "important");
    old.now = el.style.getPropertyValue("background-color");
    painted.set(el, old);
  }

  function paint(el) {
    if (!el.style || !el.isConnected || el.matches(SKIP)) return;
    if (painted.has(el)) still(el, () => { restore(el); apply(el); }); else apply(el);
  }

  function apply(el) {
    let c = read(el);
    if (blank && el === document.documentElement && c && !c.a) c = blank;
    if (!c || !darkened(c)) return;
    if (el.querySelector(":scope > video")) return;   // keep letterboxes black
    set(el, slate(c));
  }

  // What the browser draws behind a page that sets no background.
  function canvasColor(scheme = "") {
    const probe = document.createElement("div");
    probe.style.cssText = "display:none;background-color:Canvas" +
      (scheme && `;color-scheme:${scheme}`);
    document.documentElement.append(probe);
    const c = parse(getComputedStyle(probe).backgroundColor);
    probe.remove();
    return c;
  }

  // The color that fills the page, or null when Auto Dark Mode didn't darken it.
  function findBase() {
    const solid = (el) => {
      const c = el?.style && original(el);
      return c && c.a >= ALPHA_MIN ? c : null;
    };
    const own = [document.documentElement, document.body].map(solid).filter(Boolean);
    blank = null;
    if (!autoDark) return null;
    if (own.length) return own.find(darkened)?.rgb ?? null;
    if (top && !optsOut(getComputedStyle(document.documentElement))) {
      const c = { ...canvasColor(), auto: true };
      if (c.rgb && darkened(c)) blank = c;       // shows in margins at least
    }
    for (const el of document.elementsFromPoint(innerWidth / 2, innerHeight / 2)) {
      const r = el.getBoundingClientRect();
      if (r.width < innerWidth * 0.8 || r.height < innerHeight * 0.8) continue;
      const c = solid(el);
      if (c) return darkened(c) ? c.rgb : null;
    }
    if (!top) return [18, 18, 18];  // a see-through frame shows its parent
    return blank && blank.rgb;
  }

  function add(node) {
    if (node.nodeType !== Node.ELEMENT_NODE) return;
    queue.add(node);
    for (const el of node.getElementsByTagName("*")) queue.add(el);
  }

  function watch(root) {
    if (roots.has(root)) return;
    roots.add(root);
    observer.observe(root, WATCH);
    root.addEventListener("transitionend", onFade);
    for (const el of root.children) add(el);
  }

  // An element read in the middle of a fade may have become light since.
  function onFade(e) {
    if (e.propertyName !== "background-color" || painted.has(e.target)) return;
    if (!on || !base || e.target.matches(SKIP)) return;
    still(e.target, () => apply(e.target));
    observer.takeRecords();
  }

  function schedule() {
    if (scheduled || !queue.size) return;
    scheduled = true;
    // Hidden and idle tabs may get no animation frames, so a timer backs it up.
    const run = () => {
      clearTimeout(timer);
      cancelAnimationFrame(frame);
      work();
    };
    const timer = setTimeout(run, document.hidden ? 50 : 200);
    const frame = requestAnimationFrame(run);
  }

  function work() {
    scheduled = false;
    if (!alive()) { stop(); return; }
    if (!on || !base) { queue.clear(); return; }
    const end = performance.now() + SLICE_MS;
    for (const el of queue) {
      queue.delete(el);
      const shadow = chrome.dom?.openOrClosedShadowRoot && el instanceof HTMLElement
        ? chrome.dom.openOrClosedShadowRoot(el) : el.shadowRoot;
      if (shadow) watch(shadow);
      paint(el);
      if (performance.now() > end) break;
    }
    observer.takeRecords();          // our own style changes
    schedule();
  }

  const observer = new MutationObserver((records) => {
    let page = false;
    for (const r of records) {
      if (r.type === "childList") {
        r.addedNodes.forEach(add);
        if (!base) {
          // Apps often build the page after load.
          if ([...r.addedNodes].some((n) => n.nodeName === "BODY")) page = true;
          else rescanLater();
        }
        for (const n of r.removedNodes) if (painted.size && n.nodeType === 1) prune();
      } else if (r.target === document.documentElement || r.target === document.body) {
        page = true;                 // likely a theme switch
      } else if (r.attributeName === "style") {
        queue.add(r.target);
      } else {
        add(r.target);               // a class can restyle what it contains
      }
    }
    if (page) rescanSoon();
    if (base) schedule(); else queue.clear();
  });

  let pruning = false;
  function prune() {
    if (pruning) return;
    pruning = true;
    setTimeout(() => {
      pruning = false;
      for (const el of painted.keys()) if (!el.isConnected) painted.delete(el);
      for (const r of roots) if (r.host && !r.host.isConnected) roots.delete(r);
    }, 5000);
  }

  function rescanSoon() {
    clearTimeout(rescanTimer);
    rescanTimer = setTimeout(rescan, 100);
  }

  let later = 0;
  function rescanLater() {
    later ||= setTimeout(() => { later = 0; rescan(); }, 500);
  }

  function rescan() {
    if (!on || !document.documentElement) return;
    if (!alive()) { stop(); return; }
    detectAutoDark();
    const next = findBase();
    if (!next) {
      base = null;
      queue.clear();
      for (const el of [...painted.keys()]) restore(el);
    } else {
      base = next;
      const html = document.documentElement;
      for (const root of roots) {
        for (const el of root.querySelectorAll("*")) if (el !== html) queue.add(el);
      }
      if (!painted.has(html)) paint(html);
    }
    observer.takeRecords();
    schedule();
  }

  const scheme = matchMedia("(prefers-color-scheme: dark)");
  const onLoad = (e) => { if (e.target.nodeName === "LINK" || e.target === document) rescanSoon(); };

  function start() {
    if (on) return;
    on = true;
    watch(document);
    rescan();
    document.addEventListener("DOMContentLoaded", rescan);
    document.addEventListener("load", onLoad, true);   // late style sheets
    addEventListener("load", rescanSoon);
    scheme.addEventListener("change", rescanSoon);
  }

  function stop() {
    on = false;
    observer.disconnect();
    clearTimeout(rescanTimer);
    document.removeEventListener("DOMContentLoaded", rescan);
    document.removeEventListener("load", onLoad, true);
    removeEventListener("load", rescanSoon);
    scheme.removeEventListener("change", rescanSoon);
    queue.clear();
    for (const root of roots) root.removeEventListener("transitionend", onFade);
    roots.clear();
    for (const el of [...painted.keys()]) restore(el);
    base = null;
  }

  function update(off) {
    const paused = Boolean(off?.[host]);
    if (paused) stop(); else start();
    if (top && alive()) chrome.runtime.sendMessage({ paused }).catch(() => {});
  }

  chrome.storage.local.get("off").then(({ off }) => update(off));
  chrome.storage.onChanged.addListener((changes, area) => {
    if (area === "local" && changes.off) update(changes.off.newValue);
  });
})();
