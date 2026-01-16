class Factory:
    @staticmethod
    def valid_note():
        return {
            "title": "Пример",
            "content": "Это пример заметки"
        }

    @staticmethod
    def invalid_note():
        return {
            "title": "",
            "content": ""
        }