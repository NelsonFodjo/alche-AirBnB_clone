#!/usr/bin/python3
"""Defines unit tests for models/engine/file_storage.py."""
import os
import unittest
from models import storage
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestFileStorage(unittest.TestCase):
    """Unit tests for the FileStorage class."""

    def setUp(self):
        """Reset storage and remove file.json before each test."""
        storage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation_and_all(self):
        """Test FileStorage instantiation and all() return type."""
        self.assertIsInstance(storage, FileStorage)
        self.assertIsInstance(storage.all(), dict)

    def test_new_save_reload(self):
        """Test new(), save(), and reload() round-trip persistence."""
        m = BaseModel()
        m.name = "TestModel"
        storage.save()
        self.assertTrue(os.path.exists("file.json"))
        storage._FileStorage__objects = {}
        storage.reload()
        key = "BaseModel.{}".format(m.id)
        self.assertIn(key, storage.all())
        self.assertEqual(storage.all()[key].name, "TestModel")

    def test_reload_missing_file(self):
        """Test reload() does nothing when file.json does not exist."""
        storage.reload()
        self.assertEqual(storage.all(), {})


if __name__ == "__main__":
    unittest.main()
