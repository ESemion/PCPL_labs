from abc import ABC, abstractmethod


class Order(ABC):
    """Абстрактный продукт — базовый заказ."""

    def __init__(self, order_id: str, base_price: float):
        self.order_id = order_id
        self.base_price = base_price

    @abstractmethod
    def get_cost(self) -> float:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass


class StandardOrder(Order):
    """Конкретный продукт — стандартный заказ без доплаты за доставку."""

    def get_cost(self) -> float:
        return float(self.base_price)

    def get_description(self) -> str:
        return f"Стандартный заказ #{self.order_id}"


class ExpressOrder(Order):
    """Конкретный продукт — экспресс-заказ с фиксированной надбавкой 500 руб."""

    EXPRESS_FEE = 500.0

    def get_cost(self) -> float:
        return float(self.base_price) + self.EXPRESS_FEE

    def get_description(self) -> str:
        return f"Экспресс-заказ #{self.order_id}"


class OrderCreator(ABC):
    """Абстрактный создатель, объявляющий фабричный метод."""

    @abstractmethod
    def create_order(self, order_id: str, base_price: float) -> Order:
        pass

    def prepare_summary(self, order_id: str, base_price: float) -> str:
        order = self.create_order(order_id, base_price)
        return f"{order.get_description()} | Итого: {order.get_cost():.2f} руб."


class StandardOrderCreator(OrderCreator):
    """Конкретный создатель стандартных заказов."""

    def create_order(self, order_id: str, base_price: float) -> Order:
        return StandardOrder(order_id, base_price)


class ExpressOrderCreator(OrderCreator):
    """Конкретный создатель экспресс-заказов."""

    def create_order(self, order_id: str, base_price: float) -> Order:
        return ExpressOrder(order_id, base_price)
