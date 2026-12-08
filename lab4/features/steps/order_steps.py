import sys
from pathlib import Path
from unittest.mock import MagicMock
from behave import given, when, then

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from patterns.factory_method import ExpressOrderCreator, StandardOrderCreator
from patterns.decorator import GiftWrapDecorator, InsuranceDecorator
from patterns.observer import EmailNotifier, OrderTracker, SmsNotifier


@given('an express order "{order_id}" with base price {price:d} created via factory')
def step_given_express_order(context, order_id, price):
    context.order = ExpressOrderCreator().create_order(order_id, price)


@given('a standard order "{order_id}" with base price {price:d} created via factory')
def step_given_standard_order(context, order_id, price):
    context.order = StandardOrderCreator().create_order(order_id, price)


@when('I wrap the order with gift wrap and insurance')
def step_when_wrap_both(context):
    context.order = InsuranceDecorator(GiftWrapDecorator(context.order))


@when('I wrap the order with gift wrap only')
def step_when_wrap_gift_only(context):
    context.order = GiftWrapDecorator(context.order)


@then('the final order cost should be {expected_cost:f}')
def step_then_check_cost(context, expected_cost):
    assert context.order.get_cost() == expected_cost, (
        f"Expected {expected_cost}, got {context.order.get_cost()}"
    )


@then('the order description should contain "{expected_text}"')
def step_then_check_description(context, expected_text):
    desc = context.order.get_description()
    assert expected_text in desc, f"'{expected_text}' not found in '{desc}'"


@given('an order tracker for order "{order_id}" with mocked email and sms notifiers')
def step_given_tracker_with_mocks(context, order_id):
    context.mock_email_gateway = MagicMock()
    context.mock_sms_gateway = MagicMock()
    context.tracker = OrderTracker(order_id)
    context.tracker.attach(EmailNotifier("test@bmstu.ru", sender=context.mock_email_gateway))
    context.tracker.attach(SmsNotifier("+79990001122", sender=context.mock_sms_gateway))


@when('the order status changes to "{new_status}"')
def step_when_status_changes(context, new_status):
    context.tracker.set_status(new_status)


@then('both email and sms gateways should be called once with order "{order_id}" and status "{expected_status}"')
def step_then_check_gateways(context, order_id, expected_status):
    context.mock_email_gateway.assert_called_once_with(
        "test@bmstu.ru",
        f"Заказ #{order_id} изменил статус на: {expected_status}"
    )
    context.mock_sms_gateway.assert_called_once_with(
        "+79990001122",
        f"SMS [{order_id}]: {expected_status}"
    )
