from patterns.factory_method import Order


class OrderDecorator(Order):
    """Базовый декоратор заказа, оборачивающий компонент Order."""

    def __init__(self, wrapped_order: Order):
        super().__init__(wrapped_order.order_id, wrapped_order.base_price)
        self._wrapped = wrapped_order

    def get_cost(self) -> float:
        return self._wrapped.get_cost()

    def get_description(self) -> str:
        return self._wrapped.get_description()


class GiftWrapDecorator(OrderDecorator):
    """Конкретный декоратор: добавляет подарочную упаковку (+200 руб.)."""

    GIFT_WRAP_PRICE = 200.0

    def get_cost(self) -> float:
        return self._wrapped.get_cost() + self.GIFT_WRAP_PRICE

    def get_description(self) -> str:
        return f"{self._wrapped.get_description()}, подарочная упаковка"


class InsuranceDecorator(OrderDecorator):
    """Конкретный декоратор: добавляет страховку (+10% к текущей стоимости)."""

    INSURANCE_RATE = 0.10

    def get_cost(self) -> float:
        return round(self._wrapped.get_cost() * (1 + self.INSURANCE_RATE), 2)

    def get_description(self) -> str:
        return f"{self._wrapped.get_description()}, страховка"
