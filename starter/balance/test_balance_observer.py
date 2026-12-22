import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import Mock
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from balance.balance import Balance
from balance.balance_observer import LowBalanceAlertObserver, PrintObserver


class TestLowBalanceAlertObserver(unittest.TestCase):

    def setUp(self):
        self.balance = Balance.get_instance()
        self.balance.reset()

    def test_alert_triggers_on_low_balance(self):
        observer = LowBalanceAlertObserver(threshold=50)
        self.balance.register_observer(observer)
        self.addCleanup(self.balance.unregister_observer, observer)

        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME))
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE))
        self.assertTrue(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME))
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE))
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE))
        self.assertTrue(observer.alert_triggered)

    def test_warning_is_printed_when_balance_first_drops_below_threshold(self):
        observer = LowBalanceAlertObserver(threshold=100)
        self.balance.register_observer(observer)
        self.addCleanup(self.balance.unregister_observer, observer)
        output = StringIO()

        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME))
        with redirect_stdout(output):
            self.balance.apply_transaction(
                Transaction(50, TransactionCategory.EXPENSE))

        self.assertIn("WARNING: Low balance!", output.getvalue())
        self.assertIn("$50.00", output.getvalue())
        self.assertTrue(observer.alert_triggered)

    def test_warning_is_not_repeated_until_balance_recovers(self):
        observer = LowBalanceAlertObserver(threshold=100)
        self.balance.register_observer(observer)
        self.addCleanup(self.balance.unregister_observer, observer)
        output = StringIO()

        with redirect_stdout(output):
            self.balance.apply_transaction(
                Transaction(50, TransactionCategory.EXPENSE))
            self.balance.apply_transaction(
                Transaction(25, TransactionCategory.EXPENSE))

        self.assertEqual(output.getvalue().count("WARNING: Low balance!"), 1)

    def test_observer_is_notified_once_per_change(self):
        observer = Mock()
        transaction = Transaction(100, TransactionCategory.INCOME)
        self.balance.register_observer(observer)
        self.addCleanup(self.balance.unregister_observer, observer)
        self.balance.register_observer(observer)

        self.balance.apply_transaction(transaction)

        observer.update.assert_called_once_with(self.balance, transaction)

    def test_direct_income_and_expense_methods_notify_observers(self):
        observer = Mock()
        self.balance.register_observer(observer)
        self.addCleanup(self.balance.unregister_observer, observer)

        self.balance.add_income(100)
        self.balance.add_expense(40)

        transactions = [call.args[1]
                        for call in observer.update.call_args_list]
        self.assertEqual(
            [transaction.category for transaction in transactions],
            [TransactionCategory.INCOME, TransactionCategory.EXPENSE],
        )
        self.assertEqual(
            [transaction.amount for transaction in transactions], [100, 40])

    def test_print_observer_reports_updated_balance(self):
        observer = PrintObserver()
        self.balance.register_observer(observer)
        self.addCleanup(self.balance.unregister_observer, observer)
        output = StringIO()

        with redirect_stdout(output):
            self.balance.add_income(25)

        self.assertIn("Current balance: $25.00", output.getvalue())

    def test_unregistered_observer_stops_receiving_updates(self):
        observer = Mock()
        self.balance.register_observer(observer)

        self.assertTrue(self.balance.unregister_observer(observer))
        self.assertFalse(self.balance.unregister_observer(observer))
        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME))

        observer.update.assert_not_called()

    def test_invalid_observer_is_rejected(self):
        with self.assertRaises(TypeError):
            self.balance.register_observer(object())

    def test_notifications_use_a_snapshot_of_subscribers(self):
        later_observer = Mock()
        first_observer = Mock()
        first_observer.update.side_effect = (
            lambda balance, transaction: self.balance.unregister_observer(
                later_observer))
        self.balance.register_observer(first_observer)
        self.balance.register_observer(later_observer)
        self.addCleanup(self.balance.unregister_observer, first_observer)
        self.addCleanup(self.balance.unregister_observer, later_observer)

        transaction = Transaction(100, TransactionCategory.INCOME)
        self.balance.apply_transaction(transaction)

        first_observer.update.assert_called_once_with(
            self.balance, transaction)
        later_observer.update.assert_called_once_with(
            self.balance, transaction)


if __name__ == "__main__":
    unittest.main()
