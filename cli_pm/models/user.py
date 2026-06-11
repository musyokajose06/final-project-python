class Person:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value: str):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value: str):
        if "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value.strip()

    def __str__(self):
        return f"{self._name} <{self._email}>"


class User(Person):
    _id_counter = 1

    def __init__(self, name: str, email: str, user_id: int = None):
        super().__init__(name, email)
        if user_id is not None:
            self._id = user_id
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1
        else:
            self._id = User._id_counter
            User._id_counter += 1
        self.project_ids: list[int] = []

    @property
    def id(self):
        return self._id

    def add_project(self, project_id: int):
        if project_id not in self.project_ids:
            self.project_ids.append(project_id)

    def __repr__(self):
        return f"User(id={self._id}, name='{self._name}', email='{self._email}')"

    def __str__(self):
        return f"[User #{self._id}] {self._name} ({self._email}) | Projects: {len(self.project_ids)}"

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "name": self._name,
            "email": self._email,
            "project_ids": self.project_ids,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        user = cls(data["name"], data["email"], user_id=data["id"])
        user.project_ids = data.get("project_ids", [])
        return user
    
# Example usage:
# if __name__ == "__main__":
#     user1 = User("Alice Smith", "alice@example.com")
#     user2 = User("Bob Johnson", "bob@example.com")
#     print(user1)
#     print(user2)
#     print(user1.to_dict())
#     print(User.from_dict(user1.to_dict()))