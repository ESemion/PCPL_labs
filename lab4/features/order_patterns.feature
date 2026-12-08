Feature: Order creation, decoration and status tracking
  As an e-commerce order subsystem
  I want to create orders via factories, decorate them with extra services, and notify observers
  So that order processing is extensible and testable

  Scenario: Create an express order and decorate with gift wrap and insurance
    Given an express order "ORD-101" with base price 2000 created via factory
    When I wrap the order with gift wrap and insurance
    Then the final order cost should be 2970.0
    And the order description should contain "подарочная упаковка, страховка"

  Scenario: Create a standard order with gift wrap only
    Given a standard order "ORD-102" with base price 1500 created via factory
    When I wrap the order with gift wrap only
    Then the final order cost should be 1700.0

  Scenario: Notify mocked email and sms gateways on status change
    Given an order tracker for order "ORD-103" with mocked email and sms notifiers
    When the order status changes to "Передан курьеру"
    Then both email and sms gateways should be called once with order "ORD-103" and status "Передан курьеру"
