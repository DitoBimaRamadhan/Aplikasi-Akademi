from .user import User

class Lecturer(User):
    def __init__(self, user_id, name, email, lecturer_id, department):
        super().__init__(user_id, name, email)
        self.lecturer_id = lecturer_id
        self.department = department

    def get_lecturer_info(self):
        return f"{self.get_info()}, Lecturer ID: {self.lecturer_id}, Department: {self.department}"