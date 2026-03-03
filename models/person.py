class Person:
    _id_counter = 1

    def __init__(self, name, email):
        self._id = Person._id_counter
        Person._id_counter += 1
        self.name = name
        self.email = email

    @property
    def id(self):
        return self._id

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address")
        self._email = value

    def __str__(self):
        return f"{self.name} (ID: {self.id})"