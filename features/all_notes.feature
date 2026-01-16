Feature: Get all notes list
  Scenario: When no notes exist
    Given there are no notes in the system
    When I send a request to get all notes
    Then the response status code should be 200
    And the response should contain an empty list

  Scenario: Get notes when notes exist
    Given there is at least one note in the system
    When I send a request to get all notes
    Then the response status code should be 200
    And the response should contain a list of notes