from abc import ABC, abstractmethod
from typing import Callable, List


class OrderObserver(ABC):
    """Интерфейс наблюдателя за изменением статуса заказа."""

    @abstractmethod
    def update(self, order_id: str, status: str) -> None:
        pass


class EmailNotifier(OrderObserver):
    """Конкретный наблюдатель: отправка уведомления по e-mail."""

    def __init__(self, email: str, sender: Callable[[str, str], None] = print):
        self.email = email
        self.sender = sender

    def update(self, order_id: str, status: str) -> None:
        message = f"Заказ #{order_id} изменил статус на: {status}"
        self.sender(self.email, message)


class SmsNotifier(OrderObserver):
    """Конкретный наблюдатель: отправка SMS-уведомления."""

    def __init__(self, phone: str, sender: Callable[[str, str], None] = print):
        self.phone = phone
        self.sender = sender

    def update(self, order_id: str, status: str) -> None:
        message = f"SMS [{order_id}]: {status}"
        self.sender(self.phone, message)


class OrderTracker:
    """Субъект (издатель), уведомляющий подписчиков о смене статуса заказа."""

    def __init__(self, order_id: str):
        self.order_id = order_id
        self._status = "Создан"
        self._observers: List[OrderObserver] = []

    @property
    def status(self) -> str:
        return self._status

    def attach(self, observer: OrderObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: OrderObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def set_status(self, new_status: str) -> None:
        self._status = new_status
        self.notify()

    def notify(self) -> None:
        for observer in self._observers:
            observer.update(self.order_id, self._status)
