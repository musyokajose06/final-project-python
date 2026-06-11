class Task:
    _id_counter = 1
    VALID_STATUSES = {"pending", "in-progress", "complete"}

    def __init__(self, title: str, status: str = "pending",
                 assigned_to: str = None, project_id: int = None,
                 task_id: int = None):
        if task_id is not None:
            self._id = task_id
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1
        else:
            self._id = Task._id_counter
            Task._id_counter += 1

        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        self.project_id = project_id

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value: str):
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value: str):
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.VALID_STATUSES)}")
        self._status = value

    @property
    def assigned_to(self):
        return self._assigned_to

    @assigned_to.setter
    def assigned_to(self, value: str):
        self._assigned_to = value

    def complete(self):
        self._status = "complete"

    def __repr__(self):
        return f"Task(id={self._id}, title='{self._title}', status='{self._status}')"

    def __str__(self):
        assignee = f" | Assigned to: {self._assigned_to}" if self._assigned_to else ""
        status_icon = {"pending": "⏳", "in-progress": "🔄", "complete": "✅"}.get(self._status, "❓")
        return f"  {status_icon} [Task #{self._id}] {self._title} [{self._status}]{assignee}"

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "title": self._title,
            "status": self._status,
            "assigned_to": self._assigned_to,
            "project_id": self.project_id,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            title=data["title"],
            status=data.get("status", "pending"),
            assigned_to=data.get("assigned_to"),
            project_id=data.get("project_id"),
            task_id=data["id"],
        )
    
# Example usage:
# if __name__ == "__main__":
#     task1 = Task("Design database schema")
#     task2 = Task("Implement API endpoints", status="in-progress", assigned_to="Alice")
#     print(task1.to_dict())
#     print(Task.from_dict(task1.to_dict()))