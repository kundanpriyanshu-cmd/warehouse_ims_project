import math

from abc import ABC, abstractmethod
from warehouse_core.location import Location


class BaseProduct(ABC):
    def __init__(self, sku: str, name: str, price: float, rack: str, stock: int = 10):
        if not isinstance(sku, str) or not sku.strip():
            raise ValueError("SKU cannot be empty.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty.")
        if isinstance(price, bool):
            raise ValueError("Price must be greater than 0.")
        try:
            normalized_price = float(price)
        except (TypeError, ValueError):
            raise ValueError("Price must be greater than 0.") from None
        if not math.isfinite(normalized_price) or normalized_price <= 0:
            raise ValueError("Price must be greater than 0.")
        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError("Stock cannot be negative.")

        self.sku = sku.strip().upper()
        self.name = name.strip()
        self.price = normalized_price
        self.loc = Location(rack)   # Composition ('has-a')
        self._stock = stock         # Encapsulation (protected state)

    @property
    def stock(self) -> int:
        return self._stock

    def dispatch(self, qty: int) -> bool:
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0 or qty > self._stock:
            raise ValueError(f"[Alert] Invalid dispatch ({qty}). Stock: {self._stock}")
        self._stock -= qty
        return True

    def __eq__(self, other: object) -> bool:
        if isinstance(other, BaseProduct):
            return self.sku == other.sku
        return False

    @abstractmethod
    def calc_fee(self, days: int) -> float:
        pass


class TechItem(BaseProduct):
    def calc_fee(self, days: int) -> float:
        if isinstance(days, bool) or not isinstance(days, int) or days < 0:
            raise ValueError("Days cannot be negative.")
        return days * 2.50


class FreshItem(BaseProduct):
    def calc_fee(self, days: int) -> float:
        if isinstance(days, bool) or not isinstance(days, int) or days < 0:
            raise ValueError("Days cannot be negative.")
        return days * 5.00