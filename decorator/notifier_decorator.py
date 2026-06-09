from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass


class EmailNotifier(Notifier):
    def send(self, message: str) -> None:
        print(f"Enviando EMAIL: {message}")


class NotifierDecorator(Notifier, ABC):
    def __init__(self, wrappee: Notifier):
        self._wrappee = wrappee

    @abstractmethod
    def send(self, message: str) -> None:
        pass


class SmsDecorator(NotifierDecorator):
    def send(self, message: str) -> None:
        self._wrappee.send(message)
        print(f"Enviando SMS: {message}")


class SlackDecorator(NotifierDecorator):
    def send(self, message: str) -> None:
        self._wrappee.send(message)
        print(f"Enviando SLACK: {message}")


if __name__ == "__main__":
    n1 = EmailNotifier()
    n1.send("Olá")

    print()

    n2 = SlackDecorator(EmailNotifier())
    n2.send("Promoção")

    print()

    n3 = SlackDecorator(SmsDecorator(EmailNotifier()))
    n3.send("Sistema fora")