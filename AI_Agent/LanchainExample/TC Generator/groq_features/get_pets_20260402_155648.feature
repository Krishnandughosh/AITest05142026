Feature: GET /pets
  Background:
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |

  Scenario: Happy path - 200 OK
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets'
    Then the response status code should be 200
    And the response body should match json:
      """
      {
        "code": 200,
        "message": "ok"
      }
      """

  Scenario: Happy path - 201 Created
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets'
    Then the response status code should be 201
    And the response body should match json:
      """
      {
        "code": 201,
        "message": "ok"
      }
      """

  Scenario: 400 Bad Request
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' with invalid data
    Then the response status code should be 400
    And the response body should match json:
      """
      {
        "code": 400,
        "message": "Bad Request"
      }
      """

  Scenario: 401 Unauthorized
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' without authentication
    Then the response status code should be 401
    And the response body should match json:
      """
      {
        "code": 401,
        "message": "Unauthorized"
      }
      """

  Scenario: 403 Forbidden
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' with insufficient permissions
    Then the response status code should be 403
    And the response body should match json:
      """
      {
        "code": 403,
        "message": "Forbidden"
      }
      """

  Scenario: 404 Not Found
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/non-existent-pets'
    Then the response status code should be 404
    And the response body should match json:
      """
      {
        "code": 404,
        "message": "Not Found"
      }
      """

  Scenario Outline: Boundary values
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value      |
      | Accept       | application/json |
      | Content-Type | application/json |
    When I send a GET request to '/pets' with query parameters:
      | param | value |
      | limit | <limit> |
    Then the response status code should be 200
    Examples:
      | limit |
      | 1     |
      | 10    |
      | 100   |