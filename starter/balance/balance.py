# balance.py

from transaction.transaction_category import TransactionCategory
from transaction.transaction import Transaction
from transaction.transaction_strategy import TransactionProcessor


class Balance:
    """Singleton to track the balance."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Initialize the balance once for each singleton instance."""
        if not hasattr(self, "_balance"):
            self._balance = 0.0
            self._observers = []
            self._transaction_processor = TransactionProcessor()

    @classmethod
    def get_instance(cls):
        """Return the single shared balance tracker."""
        return cls()

    def reset(self):
        """Reset the net balance to zero."""
        self._balance = 0.0

    def add_income(self, amount):
        """Add income to the balance."""
        self.apply_transaction(Transaction(amount, TransactionCategory.INCOME))

    def add_expense(self, amount):
        """Subtract expense from the balance."""
        self.apply_transaction(
            Transaction(
                amount,
                TransactionCategory.EXPENSE))

    def register_observer(self, observer):
        """Subscribe an observer to balance changes."""
        if not callable(getattr(observer, "update", None)):
            raise TypeError("Observer must provide a callable update method.")
        if not any(registered is observer for registered in self._observers):
            self._observers.append(observer)

    def unregister_observer(self, observer):
        """Unsubscribe an observer; return whether it was registered."""
        for index, registered in enumerate(self._observers):
            if registered is observer:
                del self._observers[index]
                return True
        return False

    def _notify_observers(self, transaction):
        for observer in tuple(self._observers):
            observer.update(self, transaction)

    def apply_transaction(self, transaction):
        """
        Apply a Transaction object to update the balance.

        Args:
            transaction (Transaction): The transaction to apply.
        """
        try:
            balance_change = self._transaction_processor.process(transaction)
        except ValueError:
            raise
        self._balance += balance_change
        self._notify_observers(transaction)

    def set_transaction_strategy(self, category, strategy):
        """Set the Strategy used to calculate a category's balance change."""
        self._transaction_processor.set_strategy(category, strategy)

    def get_balance(self):
        """Get the current net balance."""
        return self._balance

    def summary(self):
        """Return a summary string of the net balance."""
        return f"Current balance: ${self._balance:.2f}"
