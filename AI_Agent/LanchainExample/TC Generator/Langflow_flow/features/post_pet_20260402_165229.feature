Feature: Pet Endpoint
  As a user
  I want to create a new pet
  So that I can manage its details

Background:
  Given the pet endpoint is available
  And I have a valid pet data
    """
    {
      "name": "Bella",
      "species": "Dog",
      "age": 3,
      "owner": "John Doe"
    }
    """

Scenario: Happy Path - Create a new pet with valid data @smoke @regression @positive
  When I send a POST request to "/pet" with the pet data
  Then the response status code should be 201
  And the response should contain the created pet details

Scenario Outline: Auth Failures - Create a new pet with invalid auth @regression @negative
  When I send a POST request to "/pet" with the pet data and "<auth>"
  Then the response status code should be <status_code>
  Examples:
    | auth          | status_code |
    | no auth       | 401        |
    | invalid token| 401        |
    | expired token| 401        |

Scenario: Edge Case - Create a new pet with missing required fields @regression @negative
  When I send a POST request to "/pet" with the pet data and missing "name" field
  Then the response status code should be 400
  And the response should contain an error message for missing "name" field

Scenario: Edge Case - Create a new pet with invalid data type @regression @negative
  When I send a POST request to "/pet" with the pet data and "age" as a string
  Then the response status code should be 400
  And the response should contain an error message for invalid "age" data type

Scenario: Boundary Value - Create a new pet with minimum age @regression @negative
  When I send a POST request to "/pet" with the pet data and "age" as 0
  Then the response status code should be 400
  And the response should contain an error message for minimum "age" value

Scenario: Boundary Value - Create a new pet with maximum age @regression @negative
  When I send a POST request to "/pet" with the pet data and "age" as 100
  Then the response status code should be 400
  And the response should contain an error message for maximum "age" value

Scenario: 404 Error - Create a new pet with invalid endpoint @regression @negative
  When I send a POST request to "/invalid-pet" with the pet data
  Then the response status code should be 404
  And the response should contain an error message for invalid endpoint

Scenario: 403 Error - Create a new pet without required permissions @regression @negative
  When I send a POST request to "/pet" with the pet data and without required permissions
  Then the response status code should be 403
  And the response should contain an error message for missing permissions