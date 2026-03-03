class Task:
    _task_counter = 1

    def __init__(self, title, assigned_to=None):
        self.id = Task._task_counter
        Task._task_counter += 1

        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to

    def mark_complete(self):
        self.status = "Complete"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(data["title"], data.get("assigned_to"))
        task.id = data.get("id", task.id)
        task.status = data.get("status", "Pending")
        return task

    def __str__(self):
        return f"[{self.status}] {self.title} (Assigned to: {self.assigned_to})"