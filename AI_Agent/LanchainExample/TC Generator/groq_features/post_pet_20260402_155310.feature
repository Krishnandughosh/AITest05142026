Feature: POST /pet
  As a user
  I want to add a new pet to the store
  So that I can manage my pets

Background:
  Given URL 'https://petstore.swagger.io/v2/pet'
  And headers:
    | Key        | Value        |
    | Content-Type | application/json |
    | Accept      | application/json |

Scenario: Add a new pet successfully
  Given a new pet with id 1, name 'Max', status 'available'
  When I send a POST request to the pet endpoint with the new pet
  Then the response status code should be 201
  And the response should contain the new pet

Scenario: Add a new pet with invalid input
  Given a new pet with id 1, name 'Max', status 'available'
  When I send a POST request to the pet endpoint with the new pet and invalid input
  Then the response status code should be 405

Scenario: Add a new pet without authentication
  Given a new pet with id 1, name 'Max', status 'available'
  When I send a POST request to the pet endpoint with the new pet without authentication
  Then the response status code should be 401

Scenario: Add a new pet with forbidden access
  Given a new pet with id 1, name 'Max', status 'available'
  When I send a POST request to the pet endpoint with the new pet with forbidden access
  Then the response status code should be 403

Scenario: Add a new pet with not found endpoint
  Given a new pet with id 1, name 'Max', status 'available'
  When I send a POST request to the not found endpoint with the new pet
  Then the response status code should be 404

Scenario Outline: Add multiple pets with different status
  Given a new pet with id <id>, name '<name>', status '<status>'
  When I send a POST request to the pet endpoint with the new pet
  Then the response status code should be <statusCode>
  Examples:
    | id | name | status | statusCode |
    | 1  | Max  | available | 201        |
    | 2  | Luna | sold     | 201        |
    | 3  | Leo  | pending  | 201        |