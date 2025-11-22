# main.py

from models.user import User
from models.student import Student
from models.lecturer import Lecturer
from models.course import Course

def main():
    # Initialize the application
    print("Welcome to the Academic Application")

    # Example usage
    user = User(user_id=1, name="John Doe", email="john.doe@example.com")
    student = Student(user_id=2, name="Jane Smith", email="jane.smith@example.com", student_id="S123", major="Computer Science")
    lecturer = Lecturer(user_id=3, name="Dr. Emily Johnson", email="emily.johnson@example.com", lecturer_id="L456", department="Mathematics")
    course = Course(course_id="C789", title="Data Structures", credits=3)

    print(user)
    print(student)
    print(lecturer)
    print(course)

if __name__ == "__main__":
    main()