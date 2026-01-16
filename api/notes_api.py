import requests

class NotesApi:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_all_notes(self):
        response = requests.get(f"{self.base_url}/notes")
        return response

    def create_note(self, data):
        response = requests.post(f"{self.base_url}/notes", json=data)
        return response

    def get_note_by_id(self, note_id):
        response = requests.get(f"{self.base_url}/notes/{note_id}")
        return response

    def update_note_by_id(self, note_id, data):
        response = requests.put(f"{self.base_url}/notes/{note_id}", json=data)
        return response

    def delete_note_by_id(self, note_id):
        response = requests.delete(f"{self.base_url}/notes/{note_id}")
        return response


