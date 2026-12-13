#!/usr/bin/python3
"""Defines unit tests for models/user.py."""
import unittest
from models.base_model import BaseModel
from models.user import User


class TestUser(unittest.TestCase):
    """Unit tests for the User class."""

    def test_inheritance_and_attributes(self):
        """Test User inherits from BaseModel and has default attributes."""
        u = User()
        self.assertIsInstance(u, BaseModel)
        self.assertEqual(u.email, "")
        self.assertEqual(u.password, "")
        self.assertEqual(u.first_name, "")
        self.assertEqual(u.last_name, "")


if __name__ == "__main__":
    unittest.main()
