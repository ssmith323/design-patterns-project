import unittest

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.transaction_strategy import (
    ExpenseStrategy,
    IncomeStrategy,
    TransactionAmountStrategy,
    TransactionProcessor,
)


class PercentageExpenseStrategy(TransactionAmountStrategy):
    def __init__(self, percentage):
        self.percentage = percentage

    def calculate_balance_change(self, amount):
        return -(amount + amount * self.percentage)


class TestTransactionStrategy(unittest.TestCase):
    def test_default_income_strategy(self):
        processor = TransactionProcessor()

        change = processor.process(
            Transaction(120, TransactionCategory.INCOME)
        )

        self.assertEqual(change, 120)

    def test_default_expense_strategy(self):
        processor = TransactionProcessor()

        change = processor.process(
            Transaction(45, TransactionCategory.EXPENSE)
        )

        self.assertEqual(change, -45)

    def test_processor_can_replace_a_category_strategy(self):
        processor = TransactionProcessor()
        processor.set_strategy(
            TransactionCategory.EXPENSE,
            PercentageExpenseStrategy(0.10),
        )

        change = processor.process(
            Transaction(100, TransactionCategory.EXPENSE)
        )

        self.assertEqual(change, -110)

    def test_rejects_invalid_category_or_strategy(self):
        processor = TransactionProcessor()

        with self.assertRaises(ValueError):
            processor.set_strategy("unknown", IncomeStrategy())
        with self.assertRaises(TypeError):
            processor.set_strategy(
                TransactionCategory.INCOME,
                object(),
            )


if __name__ == "__main__":
    unittest.main()
