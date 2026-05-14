Feature: DELETE /pets/{petId}

Background:
  Given URL 'https://petstore.swagger.io/v2/pets'
  And headers:
    | Key          | Value        |
    | Accept       | application/json |
    | Content-Type | application/json |

Scenario: Happy Path - Pet deleted successfully
  Given petId = 12345
  When DELETE /pets/{petId} with headers
  Then response status code is 200
  And response body contains:
    | Key          | Value        |
    | code         | 200          |
    | message      | null         |

Scenario: Happy Path - Pet already deleted
  Given petId = 12345
  When DELETE /pets/{petId} with headers
  Then response status code is 200
  And response body contains:
    | Key          | Value        |
    | code         | 200          |
    | message      | null         |

Scenario: Bad Request - Invalid petId
  Given petId = abcde
  When DELETE /pets/{petId} with headers
  Then response status code is 400
  And response body contains:
    | Key          | Value        |
    | code         | 400          |
    | message      | null         |

Scenario: Unauthorized - Missing Authorization
  Given petId = 12345
  When DELETE /pets/{petId} without headers
  Then response status code is 401
  And response body contains:
    | Key          | Value        |
    | code         | 401          |
    | message      | Unauthorized |

Scenario: Forbidden - Invalid Authorization
  Given petId = 12345
  When DELETE /pets/{petId} with invalid headers
  Then response status code is 403
  And response body contains:
    | Key          | Value        |
    | code         | 403          |
    | message      | null         |

Scenario: Not Found - Pet not found
  Given petId = 99999
  When DELETE /pets/{petId} with headers
  Then response status code is 404
  And response body contains:
    | Key          | Value        |
    | code         | 404          |
    | message      | Pet not found |

Scenario Outline: DELETE /pets/{petId} with Examples
  Given petId = <petId>
  When DELETE /pets/{petId} with headers
  Then response status code is <statusCode>
  And response body contains:
    | Key          | Value        |
    | code         | <code>       |
    | message      | <message>    |

Examples:
  | petId | statusCode | code | message      |
  | 12345 | 200        | 200  | null         |
  | abcde | 400        | 400  | null         |
  | 99999 | 404        | 404  | Pet not found |