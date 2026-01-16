from behave import given, when, then
from api.notes_api import NotesApi
from api.api_factory import Factory
from config import base_url

@given('the note payload with title "{title}" and content "{content}"')
def step_successfully_create_note(context, title: str, content: str):
    context.note = {
        "title": title,
        "content": content
    }

@given('the note payload empty')
def step_successfully_create_note_empty(context):
    context.note = {}

@given("there are no notes in the system")
def step_no_notes(context):
    context.api = NotesApi(base_url)
    response = context.api.get_all_notes()
    for note in response.json():
        context.api.delete_note_by_id(note["id"])


@given("there is at least one note in the system")
def step_notes_exist(context):
    context.api = NotesApi(base_url)
    response = context.api.create_note(Factory.valid_note())
    context.note_id = response.json()["id"]

@given("there is an existing note")
def step_existing_note(context):
    context.api = NotesApi(base_url)
    response = context.api.create_note(Factory.valid_note())
    context.note_id = response.json()["id"]


@given("there is no note with this id")
def step_no_note_with_id(context):
    context.api = NotesApi(base_url)
    context.note_id = 999999

@when("I send a request to create the note")
def step_create_note(context):
    context.api = NotesApi(base_url)
    context.response = context.api.create_note(context.note)


@when("I send a request to get all notes")
def step_get_all_notes(context):
    context.response = context.api.get_all_notes()


@when("I send a request to get the note by valid id")
def step_get_note_valid_id(context):
    context.response = context.api.get_note_by_id(context.note_id)


@when("I send a request to get the note by invalid id")
def step_get_note_invalid_id(context):
    context.response = context.api.get_note_by_id(context.note_id)


@when("I send a request to update the note by valid id")
def step_update_note_valid_id(context):
    updated_note = {
        "title": "Updated title",
        "content": "Updated content"
    }
    context.response = context.api.update_note_by_id(context.note_id, updated_note)


@when("I send a request to update the note by invalid id")
def step_update_note_invalid_id(context):
    updated_note = {
        "title": "Updated title",
        "content": "Updated content"
    }
    context.response = context.api.update_note_by_id(context.note_id, updated_note)


@when("I send a request to delete the note by valid id")
def step_delete_note_valid_id(context):
    context.response = context.api.delete_note_by_id(context.note_id)


@when("I send a request to delete the note by invalid id")
def step_delete_note_invalid_id(context):
    context.response = context.api.delete_note_by_id(context.note_id)

@then("the response status code should be {status_code:d}")
def step_check_status_code(context, status_code):
    print(context.response.status_code, status_code)
    assert context.response.status_code == status_code


@then("the response should contain the correct title")
def step_check_title(context):
    response_json = context.response.json()
    assert response_json["title"] == context.note["title"]


@then("the response should contain an empty list")
def step_empty_list(context):
    assert context.response.json() == []


@then("the response should contain a list of notes")
def step_list_of_notes(context):
    assert isinstance(context.response.json(), list)
    assert len(context.response.json()) > 0


@then("the response should contain the correct note data")
def step_correct_note_data(context):
    response_json = context.response.json()
    assert response_json["id"] == context.note_id
    assert "title" in response_json
    assert "content" in response_json


@then("the note updated")
def step_note_updated(context):
    response_json = context.response.json()
    assert response_json["title"] == "Updated title"


@then("the note deleted")
def step_note_deleted(context):
    check_response = context.api.get_note_by_id(context.note_id)
    assert check_response.status_code == 404
