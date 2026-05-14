Feature: GET /pets
  Background:
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |

  Scenario: Happy path - 200 OK
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets'
    Then the response status code should be 200
    And the response body should be a JSON array

  Scenario: Happy path - 201 Created
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets'
    Then the response status code should be 201
    And the response body should be a JSON array

  Scenario: Bad Request - 400
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' with invalid data
    Then the response status code should be 400

  Scenario: Unauthorized - 401
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' with invalid credentials
    Then the response status code should be 401

  Scenario: Forbidden - 403
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' with insufficient permissions
    Then the response status code should be 403

  Scenario: Not Found - 404
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/non-existent-pets'
    Then the response status code should be 404

  Scenario Outline: Data-driven cases
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' with <queryParam> <queryValue>
    Then the response status code should be <statusCode>
    Examples:
      | queryParam | queryValue | statusCode |
      | id         | 123        | 200        |
      | name       | Fido       | 200        |
      | status     | available  | 200        |
      | limit      | 10         | 200        |
      | offset     | 5          | 200        |
      | invalid    | invalid    | 400        |