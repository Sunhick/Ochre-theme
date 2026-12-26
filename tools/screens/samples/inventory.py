"""Track stock levels and reorder points."""

from dataclasses import dataclass, field
from typing import Optional
import re

SKU_PATTERN = re.compile(r"^[A-Z]{3}-\d{4}$")
DEFAULT_REORDER = 10


@dataclass
class Item:
    sku: str
    name: str
    quantity: int = 0
    tags: list[str] = field(default_factory=list)

    def needs_reorder(self, threshold: Optional[int] = None) -> bool:
        # Fall back to the shop-wide default.
        limit = threshold if threshold is not None else DEFAULT_REORDER
        return self.quantity < limit


class Inventory:
    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add(self, item: Item) -> None:
        if not SKU_PATTERN.match(item.sku):
            raise ValueError(f"bad SKU: {item.sku!r}\n")
        self._items[item.sku] = item

    def low_stock(self) -> list[Item]:
        return sorted(
            (i for i in self._items.values() if i.needs_reorder()),
            key=lambda i: i.quantity,
        )
