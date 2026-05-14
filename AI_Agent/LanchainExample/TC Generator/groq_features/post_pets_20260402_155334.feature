Feature: POST /pets

Background:
  Given URL 'https://petstore.swagger.io/v2/pets'
  And headers:
    | Key          | Value        |
    | Content-Type | application/json |
    | Accept       | application/json |

Scenario: Happy path - Created
  Given a valid pet
  When I send a POST request to '/pets'
  Then the response status code should be 201
  And the response body should match json:
    """
    {
      "id": 123,
      "name": "Max",
      "photoUrls": ["string"],
      "status": "available"
    }
    """

Scenario: Happy path - Created with default id
  Given a valid pet with default id
  When I send a POST request to '/pets'
  Then the response status code should be 200
  And the response body should match json:
    """
    {
      "id": 123,
      "name": "Max",
      "photoUrls": ["string"],
      "status": "available"
    }
    """

Scenario: Bad Request - Missing fields
  Given a pet with missing fields
  When I send a POST request to '/pets'
  Then the response status code should be 400
  And the response body should match json:
    """
    {
      "code": 400,
      "message": "Bad Request"
    }
    """

Scenario: Bad Request - Invalid types
  Given a pet with invalid types
  When I send a POST request to '/pets'
  Then the response status code should be 400
  And the response body should match json:
    """
    {
      "code": 400,
      "message": "Bad Request"
    }
    """

Scenario: Unauthorized
  Given a pet and invalid token
  When I send a POST request to '/pets' with invalid token
  Then the response status code should be 401
  And the response body should match json:
    """
    {
      "code": 401,
      "message": "Unauthorized"
    }
    """

Scenario: Forbidden
  Given a pet and invalid token
  When I send a POST request to '/pets' with invalid token
  Then the response status code should be 403
  And the response body should match json:
    """
    {
      "code": 403,
      "message": "Forbidden"
    }
    """

Scenario: Not Found
  Given a pet and invalid endpoint
  When I send a POST request to '/invalid' with pet
  Then the response status code should be 404
  And the response body should match json:
    """
    {
      "code": 404,
      "message": "Not Found"
    }
    """

Scenario Outline: Data-driven cases
  Given a pet with <name>, <status>, <photoUrls>
  When I send a POST request to '/pets' with pet
  Then the response status code should be <statusCode>
  And the response body should match json:
    """
    {
      "id": 123,
      "name": "<name>",
      "photoUrls": ["<photoUrls>"],
      "status": "<status>"
    }
    """

Examples:
  | name    | status | photoUrls | statusCode |
  | Max     | available | string   | 201        |
  | Max     | sold     | string   | 201        |
  | Max     | pending  | string   | 201        |
  | Max     | available |          | 400        |
  | Max     | available | invalid  | 400        |
  | Max     | available | string   | 200        |

@smoke @regression @positive @negative
Scenario: Invalid JSON
  Given an invalid pet
  When I send a POST request to '/pets'
  Then the response status code should be 400
  And the response body should match json:
    """
    {
      "code": 400,
      "message": "Bad Request"
    }
    """

@smoke @regression @positive @negative
Scenario: Empty body
  Given an empty pet
  When I send a POST request to '/pets'
  Then the response status code should be 400
  And the response body should match json:
    """
    {
      "code": 400,
      "message": "Bad Request"
    }
    """