# transaction_adapter.py

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TransactionAdapter:
    def __init__(self, external_transaction):
        self.external_transaction = external_transaction

    def to_transaction(self):
        """Convert an external transaction to a standard Transaction."""
        category_name = str(
            getattr(
                self.external_transaction,
                "typ",
                "")).lower()
        categories = {
            "income": TransactionCategory.INCOME,
            "expense": TransactionCategory.EXPENSE,
        }

        if category_name not in categories:
            raise ValueError(
                f"Unsupported external transaction type: {
                    category_name or 'missing'}")

        return Transaction(
            self.external_transaction.amount,
            categories[category_name])
