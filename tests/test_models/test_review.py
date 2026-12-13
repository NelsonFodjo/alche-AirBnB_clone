#!/usr/bin/python3
"""Defines unit tests for models/review.py."""
import unittest
from models.base_model import BaseModel
from models.review import Review


class TestReview(unittest.TestCase):
    """Unit tests for the Review class."""

    def test_inheritance_and_attributes(self):
        """Test Review inherits from BaseModel and has default attributes."""
        r = Review()
        self.assertIsInstance(r, BaseModel)
        self.assertEqual(r.place_id, "")
        self.assertEqual(r.user_id, "")
        self.assertEqual(r.text, "")


if __name__ == "__main__":
    unittest.main()
