#!/usr/bin/python3
"""Defines unit tests for models/amenity.py."""
import unittest
from models.base_model import BaseModel
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Unit tests for the Amenity class."""

    def test_inheritance_and_attributes(self):
        """Test Amenity inherits from BaseModel and has default attributes."""
        a = Amenity()
        self.assertIsInstance(a, BaseModel)
        self.assertEqual(a.name, "")


if __name__ == "__main__":
    unittest.main()
