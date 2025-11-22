import unittest
from models.student import Student

class TestStudent(unittest.TestCase):
    def setUp(self):
        self.student = Student(id=1, name="John Doe", email="john.doe@example.com", student_id="S123", major="Computer Science")

    def test_student_initialization(self):
        self.assertEqual(self.student.id, 1)
        self.assertEqual(self.student.name, "John Doe")
        self.assertEqual(self.student.email, "john.doe@example.com")
        self.assertEqual(self.student.student_id, "S123")
        self.assertEqual(self.student.major, "Computer Science")

    def test_student_methods(self):
        # Add tests for any specific methods in the Student class
        pass

if __name__ == '__main__':
    unittest.main()