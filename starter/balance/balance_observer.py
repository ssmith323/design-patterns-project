# balance_observer.py

from abc import ABC, abstractmethod


class IBalanceObserver(ABC):
    @abstractmethod
    def update(self, balance, transaction):
        """Handle balance updates."""
        pass


class PrintObserver(IBalanceObserver):
    def update(self, balance, transaction):
        """Print balance update message."""
        print(
            f"Balance updated: {balance.summary()} "
            f"({transaction.category.value}: ${transaction.amount:.2f})"
        )


class LowBalanceAlertObserver(IBalanceObserver):
    def __init__(self, threshold):
        self.threshold = threshold
        self.alert_triggered = False

    def update(self, balance, transaction):
        """Alert if balance drops below threshold."""
        is_low = balance.get_balance() < self.threshold
        if is_low and not self.alert_triggered:
            print(
                f"WARNING: Low balance! Current balance is "
                f"${balance.get_balance():.2f}; threshold is "
                f"${self.threshold:.2f}."
            )
        self.alert_triggered = is_low
