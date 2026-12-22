from abc import ABC, abstractmethod

from transaction.transaction_category import TransactionCategory


class TransactionAmountStrategy(ABC):
    @abstractmethod
    def calculate_balance_change(self, amount):
        """Calculate the amount to add to or subtract from the balance."""
        pass


class IncomeStrategy(TransactionAmountStrategy):
    def calculate_balance_change(self, amount):
        return amount


class ExpenseStrategy(TransactionAmountStrategy):
    def calculate_balance_change(self, amount):
        return -amount


class TransactionProcessor:
    """Apply a strategy based on a transaction category."""

    def __init__(self):
        self._strategies = {
            TransactionCategory.INCOME: IncomeStrategy(),
            TransactionCategory.EXPENSE: ExpenseStrategy(),
        }

    def set_strategy(self, category, strategy):
        if category not in (
                TransactionCategory.INCOME,
                TransactionCategory.EXPENSE):
            raise ValueError(f"Unsupported transaction category: {category}")
        if not isinstance(strategy, TransactionAmountStrategy):
            raise TypeError(
                "Strategy must implement TransactionAmountStrategy.")
        self._strategies[category] = strategy

    def process(self, transaction):
        if transaction.category not in self._strategies:
            raise ValueError(
                f"Unsupported transaction category: {transaction.category}"
            )
        return self._strategies[transaction.category].calculate_balance_change(
            transaction.amount
        )
