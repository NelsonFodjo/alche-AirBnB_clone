#!/usr/bin/python3
"""Defines unit tests for models/engine/file_storage.py."""
import os
import unittest
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestFileStorage(unittest.TestCase):
    """Unit tests for the FileStorage class."""

    def setUp(self):
        """Remove file.json before each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")
        self.storage = FileStorage()
        self.storage.all().clear()

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation_and_all(self):
        """Test FileStorage instantiation and all() return type."""
        self.assertIsInstance(self.storage, FileStorage)
        self.assertIsInstance(self.storage.all(), dict)

    def test_new_save_reload(self):
        """Test new(), save(), and reload() round-trip persistence."""
        m = BaseModel()
        m.name = "TestModel"
        self.storage.new(m)
        self.storage.save()
        self.assertTrue(os.path.exists("file.json"))
        self.storage.all().clear()
        self.storage.reload()
        key = "BaseModel.{}".format(m.id)
        self.assertIn(key, self.storage.all())
        self.assertEqual(self.storage.all()[key].name, "TestModel")

    def test_reload_missing_file(self):
        """Test reload() does nothing when file.json does not exist."""
        self.storage.reload()
        self.assertEqual(self.storage.all(), {})


if __name__ == "__main__":
    unittest.main()
