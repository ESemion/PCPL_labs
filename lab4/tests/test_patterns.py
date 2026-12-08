import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from patterns.factory_method import (
    ExpressOrder,
    ExpressOrderCreator,
    StandardOrder,
    StandardOrderCreator,
)
from patterns.decorator import GiftWrapDecorator, InsuranceDecorator
from patterns.observer import EmailNotifier, OrderObserver, OrderTracker, SmsNotifier


class TestDesignPatternsTDD(unittest.TestCase):
    """TDD-тесты порождающего, структурного и поведенческого шаблонов."""

    def test_factory_method_creates_correct_order_types(self):
        std_order = StandardOrderCreator().create_order("A-1", 1000)
        exp_order = ExpressOrderCreator().create_order("A-2", 1000)

        self.assertIsInstance(std_order, StandardOrder)
        self.assertEqual(std_order.get_cost(), 1000.0)

        self.assertIsInstance(exp_order, ExpressOrder)
        self.assertEqual(exp_order.get_cost(), 1500.0)

    def test_decorator_chain_cost_and_description(self):
        base_order = ExpressOrderCreator().create_order("B-1", 2000)  # 2500.0
        wrapped = GiftWrapDecorator(base_order)                       # +200 = 2700.0
        insured = InsuranceDecorator(wrapped)                         # +10% = 2970.0

        self.assertEqual(insured.get_cost(), 2970.0)
        self.assertEqual(
            insured.get_description(),
            "Экспресс-заказ #B-1, подарочная упаковка, страховка"
        )

    def test_observer_attach_detach_and_status_update(self):
        tracker = OrderTracker("C-1")
        received_events = []

        class StubObserver(OrderObserver):
            def update(self, order_id: str, status: str) -> None:
                received_events.append((order_id, status))

        obs = StubObserver()
        tracker.attach(obs)
        tracker.set_status("Оплачен")
        tracker.detach(obs)
        tracker.set_status("Доставлен")

        self.assertEqual(received_events, [("C-1", "Оплачен")])


class TestDesignPatternsMocks(unittest.TestCase):
    """Модульные тесты с использованием Mock-объектов (unittest.mock)."""

    def test_tracker_notifies_mocked_observers(self):
        tracker = OrderTracker("M-101")
        mock_observer_1 = MagicMock(spec=OrderObserver)
        mock_observer_2 = MagicMock(spec=OrderObserver)

        tracker.attach(mock_observer_1)
        tracker.attach(mock_observer_2)
        tracker.set_status("Готов к выдаче")

        mock_observer_1.update.assert_called_once_with("M-101", "Готов к выдаче")
        mock_observer_2.update.assert_called_once_with("M-101", "Готов к выдаче")

    def test_notifiers_delegate_to_mocked_gateways(self):
        mock_email_gateway = MagicMock()
        mock_sms_gateway = MagicMock()

        tracker = OrderTracker("M-202")
        tracker.attach(EmailNotifier("user@example.com", sender=mock_email_gateway))
        tracker.attach(SmsNotifier("+79001112233", sender=mock_sms_gateway))

        tracker.set_status("Отменён")

        mock_email_gateway.assert_called_once_with(
            "user@example.com",
            "Заказ #M-202 изменил статус на: Отменён"
        )
        mock_sms_gateway.assert_called_once_with(
            "+79001112233",
            "SMS [M-202]: Отменён"
        )


if __name__ == "__main__":
    unittest.main()
