Feature: Order Transaction
  Test related to Order Transactions

  Scenario Outline: Verify Order Success Message showed in details page
    Given place the item order with "<username>" and "<password>"
    And the user is on landing page

    When I login to portal with "<username>" and "<password>"
    And navigate to orders page
    And select the orderID

    Then order message is successfully displayed

    Examples:
      | username                 | password    |
      | durmazcagatay@gmail.com  | 28191996.cD |
      | durmazatalay6@gmail.com  | 28191996.Cd |