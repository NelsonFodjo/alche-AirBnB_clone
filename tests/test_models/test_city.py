#!/usr/bin/python3
"""Defines unit tests for models/city.py."""
import unittest
from models.base_model import BaseModel
from models.city import City


class TestCity(unittest.TestCase):
    """Unit tests for the City class."""

    def test_inheritance_and_attributes(self):
        """Test City inherits from BaseModel and has default attributes."""
        c = City()
        self.assertIsInstance(c, BaseModel)
        self.assertEqual(c.state_id, "")
        self.assertEqual(c.name, "")


if __name__ == "__main__":
    unittest.main()
