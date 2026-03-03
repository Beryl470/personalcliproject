from models.task import Task

class Project:
    _project_counter = 1

    def __init__(self, title, description, due_date):
        self.id = Project._project_counter
        Project._project_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.mark_complete()
                return True
        return False

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks]
        }

    @classmethod
    def from_dict(cls, data):
        proj = cls(data["title"], data["description"], data["due_date"])
        for t in data.get("tasks", []):
            proj.tasks.append(Task.from_dict(t))
        return proj

    def __str__(self):
        return f"{self.title} (Due: {self.due_date})"