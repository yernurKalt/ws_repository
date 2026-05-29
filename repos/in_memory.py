
from repos.base_repo import Repository


class InMemoryRepository(Repository):
    def __init__(self):
        self.all_data = {}

    def save(self, data: dict):
        if data['email'] in self.all_data:
            raise ValueError("duplicate email")
        self.all_data[data['email']] = data

    def find_by_email(self, email):
        result = self.all_data.get(email)
        return result
