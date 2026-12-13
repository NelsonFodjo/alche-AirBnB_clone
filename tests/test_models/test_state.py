#!/usr/bin/python3
"""Defines unit tests for models/state.py."""
import unittest
from models.base_model import BaseModel
from models.state import State


class TestState(unittest.TestCase):
    """Unit tests for the State class."""

    def test_inheritance_and_attributes(self):
        """Test State inherits from BaseModel and has default attributes."""
        s = State()
        self.assertIsInstance(s, BaseModel)
        self.assertEqual(s.name, "")


if __name__ == "__main__":
    unittest.main()
