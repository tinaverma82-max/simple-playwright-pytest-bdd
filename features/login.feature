Feature: Login validation

Background:
Given I set-up a user as "my-test-user"

@REQ-LOGIN-001 @smoke
Scenario: Invalid password shows an error
Given I navigate to "https://the-internet.herokuapp.com/login"
When I log in with username "tomsmith" and password "wrong-password"
Then the invalid password error is displayed
