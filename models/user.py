from models.person import Person
from models.project import Project

class User(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects]
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data["email"])
        for proj_data in data.get("projects", []):
            user.projects.append(Project.from_dict(proj_data))
        return user