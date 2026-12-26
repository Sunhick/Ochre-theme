// The toolbar button turns Ochre Pages off or on for the current site.
// The list of sites that are off stays in this browser profile.

chrome.action.onClicked.addListener(async (tab) => {
  let url;
  try { url = new URL(tab.url); } catch { return; }
  if (!/^(https?|file):$/.test(url.protocol)) return;
  const { off = {} } = await chrome.storage.local.get("off");
  if (off[url.hostname]) delete off[url.hostname]; else off[url.hostname] = true;
  await chrome.storage.local.set({ off });
});

chrome.runtime.onMessage.addListener(({ paused }, sender) => {
  const tabId = sender.tab?.id;
  if (tabId === undefined) return;
  chrome.action.setBadgeText({ tabId, text: paused ? "off" : "" });
  chrome.action.setTitle({
    tabId, title: paused ? "Ochre Pages is off here. Click to turn it on."
                         : "Ochre Pages is on here. Click to turn it off." });
});
