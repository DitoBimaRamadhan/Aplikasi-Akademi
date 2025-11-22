from .user import User

class Student(User):
    def __init__(self, user_id, name, email, student_id, major):
        super().__init__(user_id, name, email)
        self.student_id = student_id
        self.major = major

    def get_student_info(self):
        return f"{self.get_info()}, Student ID: {self.student_id}, Major: {self.major}"