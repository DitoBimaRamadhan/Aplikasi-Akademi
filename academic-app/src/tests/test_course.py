import unittest
from models.course import Course

class TestCourse(unittest.TestCase):

    def setUp(self):
        self.course = Course(course_id=101, title="Introduction to Python", credits=3)

    def test_course_creation(self):
        self.assertEqual(self.course.course_id, 101)
        self.assertEqual(self.course.title, "Introduction to Python")
        self.assertEqual(self.course.credits, 3)

    def test_course_title(self):
        self.course.title = "Advanced Python"
        self.assertEqual(self.course.title, "Advanced Python")

    def test_course_credits(self):
        self.course.credits = 4
        self.assertEqual(self.course.credits, 4)

if __name__ == '__main__':
    unittest.main()