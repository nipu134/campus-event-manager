"""Strategy pattern: ticket price depends on the user's role."""
from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    @abstractmethod
    def price(self, base_fee):
        """Return the amount the user must pay."""


class FullPrice(PricingStrategy):
    def price(self, base_fee):
        return round(base_fee, 2)


class StudentDiscount(PricingStrategy):
    def price(self, base_fee):
        return round(base_fee * 0.5, 2)


class StaffDiscount(PricingStrategy):
    def price(self, base_fee):
        return round(base_fee * 0.8, 2)


_STRATEGIES = {"student": StudentDiscount, "staff": StaffDiscount}


def get_pricing_strategy(role):
    return _STRATEGIES.get(role, FullPrice)()
