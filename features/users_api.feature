Feature: Users API

@REQ-USERS-001 @api
Scenario: Create a user
When I create a user named "Test User" with email "test.user@example.com"
Then the response status is 201
And the response matches the user contract
And the response user is named "Test User"

@REQ-USERS-002 @api
Scenario: Get an existing user
When I request the user with id 1
Then the response status is 200
And the response matches the user contract
