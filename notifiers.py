
from typing import Protocol

class Notifier(Protocol):
    def send(self, message: str) -> None:
        ...

class EmailNotifier:
    def send(self, message: str) -> None:
        print(f"Email Notification: {message}")

class SmsNotifier:
    def send(self, message: str) -> None:
        print(f"SMS Notification: {message}")

def notify_user(notifier: Notifier, message: str) -> None:
    notifier.send(message)