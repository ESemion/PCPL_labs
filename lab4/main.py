from patterns.factory_method import ExpressOrderCreator, StandardOrderCreator
from patterns.decorator import GiftWrapDecorator, InsuranceDecorator
from patterns.observer import EmailNotifier, OrderTracker, SmsNotifier


def main():
    # 1. Порождающий шаблон (Factory Method): создание заказов через фабрики
    standard_creator = StandardOrderCreator()
    express_creator = ExpressOrderCreator()

    order1 = standard_creator.create_order("ORD-101", 1500)
    order2 = express_creator.create_order("ORD-102", 2000)

    print(f"{order1.get_description()} -> {order1.get_cost():.2f} руб.")

    # 2. Структурный шаблон (Decorator): добавление упаковки и страховки к экспресс-заказу
    decorated_order = InsuranceDecorator(GiftWrapDecorator(order2))
    print(f"{decorated_order.get_description()} -> {decorated_order.get_cost():.2f} руб.")

    # 3. Поведенческий шаблон (Observer): оповещение подписчиков при смене статуса
    tracker = OrderTracker(decorated_order.order_id)
    tracker.attach(EmailNotifier("client@bmstu.ru"))
    tracker.attach(SmsNotifier("+7-999-123-45-67"))

    tracker.set_status("Передан в службу доставки")


if __name__ == "__main__":
    main()
