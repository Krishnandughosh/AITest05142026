Feature: Retrieve Pet by ID

  Background:
    Given I have a valid JWT token
    And I set the "Accept" header to "application/json"
    And I set the "Content-Type" header to "application/json"

  @smoke @positive
  Scenario: Retrieve a pet with a valid ID
    Given I have a pet with ID 1
    When I send a GET request to "/pet/1"
    Then the response status should be 200
    And the response body should contain:
      | id | 1 |
      | name | "Doggie" |
      | status | "available" |

  @regression @positive
  Scenario Outline: Retrieve a pet with various valid IDs
    Given I have a pet with ID <petId>
    When I send a GET request to "/pet/<petId>"
    Then the response status should be 200
    And the response body should contain:
      | id | <petId> |
      | name | "Pet<petId>" |
      | status | "available" |
    Examples:
      | petId |
      | 1 |
      | 12345 |
      | 987654321 |

  @negative
  Scenario: Retrieve a pet with an invalid ID (non-numeric)
    Given I have a pet with ID "abc"
    When I send a GET request to "/pet/abc"
    Then the response status should be 400
    And the response body should contain:
      | message | "Invalid ID supplied" |

  @negative
  Scenario: Retrieve a pet that does not exist
    Given I have a pet with ID 9999999999
    When I send a GET request to "/pet/9999999999"
    Then the response status should be 404
    And the response body should contain:
      | message | "Pet not found" |

  @negative
  Scenario: Retrieve a pet with ID 0
    Given I have a pet with ID 0
    When I send a GET request to "/pet/0"
    Then the response status should be 400
    And the response body should contain:
      | message | "Invalid ID supplied" |

  @negative
  Scenario: Retrieve a pet with a negative ID
    Given I have a pet with ID -5
    When I send a GET request to "/pet/-5"
    Then the response status should be 400
    And the response body should contain:
      | message | "Invalid ID supplied" |

  @negative
  Scenario: Retrieve a pet with an extremely large ID
    Given I have a pet with ID 9999999999999999999999999999
    When I send a GET request to "/pet/9999999999999999999999999999"
    Then the response status should be 400
    And the response body should contain:
      | message | "Invalid ID supplied" |

  @negative
  Scenario: Retrieve a pet with an expired JWT token
    Given I have an expired JWT token
    When I send a GET request to "/pet/1"
    Then the response status should be 401
    And the response body should contain:
      | message | "Unauthorized" |

  @negative
  Scenario: Retrieve a pet without providing a JWT token
    Given I