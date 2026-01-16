Feature: Delete note by id

  Scenario: By valid id
    Given there is an existing note
    When I send a request to delete the note by valid id
    Then the response status code should be 200
    And the note deleted

  Scenario: By invalid id
    Given there is no note with this id
    When I send a request to delete the note by invalid id
    Then the response status code should be 404