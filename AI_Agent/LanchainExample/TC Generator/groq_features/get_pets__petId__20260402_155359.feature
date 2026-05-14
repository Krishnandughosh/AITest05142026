Feature: GET /pets/{petId}
  Background:
    Given URL 'https://petstore.swagger.io/v2/pets'
    And headers:
      | Key          | Value        |
      | Accept       | application/json |
      | Content-Type | application/json |

  Scenario: Happy path - valid pet ID
    Given pet ID is 12345
    When I send a GET request to /pets/{petId}
    Then the response status code is 200
    And the response body contains:
      | id | name  | tag  |
      | 12345 | Max   | Dog  |

  Scenario: Happy path - non-existent pet ID
    Given pet ID is 67890
    When I send a GET request to /pets/{petId}
    Then the response status code is 404
    And the response body contains:
      | code | message |
      | 1    | Not found |

  Scenario: Bad request - invalid pet ID format
    Given pet ID is abcde
    When I send a GET request to /pets/{petId}
    Then the response status code is 400
    And the response body contains:
      | code | message |
      | 1    | Invalid ID |

  Scenario: Unauthorized - missing authentication
    Given no authentication
    When I send a GET request to /pets/{petId}
    Then the response status code is 401
    And the response body contains:
      | code | message |
      | 1    | Unauthorized |

  Scenario: Forbidden - invalid authentication
    Given invalid authentication
    When I send a GET request to /pets/{petId}
    Then the response status code is 403
    And the response body contains:
      | code | message |
      | 1    | Forbidden |

  Scenario Outline: Data-driven cases
    Given pet ID is <petId>
    When I send a GET request to /pets/{petId}
    Then the response status code is <statusCode>
    And the response body contains:
      | code | message |
      | <statusCode> | <message> |

  Examples:
    | petId | statusCode | message          |
    | 12345 | 200        | OK               |
    | 67890 | 404        | Not found        |
    | abcde | 400        | Invalid ID       |
    | null  | 401        | Unauthorized     |
    | 123   | 403        | Forbidden        |