class Project:
    _id_counter = 1

    def __init__(self, title: str, description: str = "", due_date: str = None,
                 owner_id: int = None, project_id: int = None):
        if project_id is not None:
            self._id = project_id
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1
        else:
            self._id = Project._id_counter
            Project._id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner_id = owner_id
        self.task_ids: list[int] = []
        self.contributor_ids: list[int] = []

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value: str):
        if not value or not value.strip():
            raise ValueError("Title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value: str):
        self._description = value

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value: str):
        self._due_date = value

    def add_task(self, task_id: int):
        if task_id not in self.task_ids:
            self.task_ids.append(task_id)

    def add_contributor(self, user_id: int):
        if user_id not in self.contributor_ids:
            self.contributor_ids.append(user_id)

    def __repr__(self):
        return f"Project(id={self._id}, title='{self._title}')"

    def __str__(self):
        due = f" | Due: {self._due_date}" if self._due_date else ""
        return (f"[Project #{self._id}] {self._title}{due}\n"
                f"  Description : {self._description or 'N/A'}\n"
                f"  Tasks       : {len(self.task_ids)} | Contributors: {len(self.contributor_ids)}")

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "title": self._title,
            "description": self._description,
            "due_date": self._due_date,
            "owner_id": self.owner_id,
            "task_ids": self.task_ids,
            "contributor_ids": self.contributor_ids,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        proj = cls(
            title=data["title"],
            description=data.get("description", ""),
            due_date=data.get("due_date"),
            owner_id=data.get("owner_id"),
            project_id=data["id"],
        )
        proj.task_ids = data.get("task_ids", [])
        proj.contributor_ids = data.get("contributor_ids", [])
        return proj
    
# Example usage:
if __name__ == "__main__":
    project1 = Project("Build CLI PM", "A simple project management tool", "2024-12-31")
    print(project1)
    print(project1.to_dict())
    print(Project.from_dict(project1.to_dict()))