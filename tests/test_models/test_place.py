#!/usr/bin/python3
"""Defines unit tests for models/place.py."""
import unittest
from models.base_model import BaseModel
from models.place import Place


class TestPlace(unittest.TestCase):
    """Unit tests for the Place class."""

    def test_inheritance_and_attributes(self):
        """Test Place inherits from BaseModel and has default attributes."""
        p = Place()
        self.assertIsInstance(p, BaseModel)
        self.assertEqual(p.city_id, "")
        self.assertEqual(p.user_id, "")
        self.assertEqual(p.name, "")
        self.assertEqual(p.description, "")
        self.assertEqual(p.number_rooms, 0)
        self.assertEqual(p.number_bathrooms, 0)
        self.assertEqual(p.max_guest, 0)
        self.assertEqual(p.price_by_night, 0)
        self.assertEqual(p.latitude, 0.0)
        self.assertEqual(p.longitude, 0.0)
        self.assertEqual(p.amenity_ids, [])


if __name__ == "__main__":
    unittest.main()
