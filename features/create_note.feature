Feature: Create a note

  Scenario: Successfully create note
    Given the note payload with title "Пример" and content "Пример заметки"
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain the correct title

  Scenario: Unsuccessful create note
    Given the note payload empty
    When I send a request to create the note
    Then the response status code should be 422