import unittest
from models.user import User

class TestUser(unittest.TestCase):

    def setUp(self):
        self.user = User(id=1, name="John Doe", email="john.doe@example.com")

    def test_user_creation(self):
        self.assertEqual(self.user.id, 1)
        self.assertEqual(self.user.name, "John Doe")
        self.assertEqual(self.user.email, "john.doe@example.com")

    def test_user_methods(self):
        # Add tests for user-related methods here
        pass

if __name__ == '__main__':
    unittest.main()