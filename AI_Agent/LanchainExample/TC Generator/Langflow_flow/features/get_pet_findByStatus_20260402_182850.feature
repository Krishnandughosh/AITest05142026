Feature: Pet Find By Status
  As a user
  I want to find pets by status
  So that I can manage pet inventory

Background:
  Given the pet store API is available
  And I have a valid API key

Scenario: Happy Path - Find pets by available status
  @smoke @regression @positive
  Given I have a valid API key
  When I send a GET request to "/pet/findByStatus" with status "available"
  Then the response status code should be 200
  And the response should contain a list of pets with status "available"

Scenario: Happy Path - Find pets by pending status
  @smoke @regression @positive
  Given I have a valid API key
  When I send a GET request to "/pet/findByStatus" with status "pending"
  Then the response status code should be 200
  And the response should contain a list of pets with status "pending"

Scenario: Happy Path - Find pets by sold status
  @smoke @regression @positive
  Given I have a valid API key
  When I send a GET request to "/pet/findByStatus" with status "sold"
  Then the response status code should be 200
  And the response should contain a list of pets with status "sold"

Scenario Outline: Edge Cases - Invalid status
  @regression @negative
  Given I have a valid API key
  When I send a GET request to "/pet/findByStatus" with status "<status>"
  Then the response status code should be 400
  Examples:
    | status    |
    | invalid   |
    | unknown   |
    |           |

Scenario: Auth Failure - No API key
  @regression @negative
  Given I do not have a valid API key
  When I send a GET request to "/pet/findByStatus" with status "available"
  Then the response status code should be 401

Scenario: Auth Failure - Invalid API key
  @regression @negative
  Given I have an invalid API key
  When I send a GET request to "/pet/findByStatus" with status "available"
  Then the response status code should be 403

Scenario: Edge Case - No pets found
  @regression @negative
  Given I have a valid API key
  And there are no pets with status "available"
  When I send a GET request to "/pet/findByStatus" with status "available"
  Then the response status code should be 200
  And the response should contain an empty list of pets

Scenario: Boundary Value - Multiple statuses
  @regression @negative
  Given I have a valid API key
  When I send a GET request to "/pet/findByStatus" with multiple statuses
  Then the response status code should be 400

Scenario: Boundary Value - Status with special characters
  @regression @negative
  Given I have a valid API key
  When I send a GET request to "/pet/findByStatus" with status "available!"
  Then the response status code should be 400

Scenario: Boundary Value - Status with numbers
  @regression @negative
  Given I have a valid API key
  When I send a GET request to "/pet/findByStatus" with status "available1"
  Then the response status code should be 400

Scenario: 404 - Invalid endpoint
  @regression @negative
  Given I have a valid API key
  When I send a GET request to "/invalid/endpoint"
  Then the response status code should be 404