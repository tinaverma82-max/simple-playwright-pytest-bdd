Feature: BrowserStack sign up validation

Background:
Given I set-up a user as "my-test-user"

@REQ-SIGNUP-001 @smoke
Scenario: Invalid password shows inline error
Given I navigate to "https://www.browserstack.com/users/sign_up" 
When I fill the form with name "Test User", email "not-an-email", password "123"
And I submit the sign up form
Then the invalid password label is displayed
