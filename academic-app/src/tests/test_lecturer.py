import unittest
from models.lecturer import Lecturer

class TestLecturer(unittest.TestCase):

    def setUp(self):
        self.lecturer = Lecturer(id=1, name="Dr. Smith", email="dr.smith@example.com", lecturer_id="L001", department="Computer Science")

    def test_lecturer_properties(self):
        self.assertEqual(self.lecturer.id, 1)
        self.assertEqual(self.lecturer.name, "Dr. Smith")
        self.assertEqual(self.lecturer.email, "dr.smith@example.com")
        self.assertEqual(self.lecturer.lecturer_id, "L001")
        self.assertEqual(self.lecturer.department, "Computer Science")

    def test_lecturer_methods(self):
        # Add tests for any methods specific to the Lecturer class
        pass

if __name__ == '__main__':
    unittest.main()