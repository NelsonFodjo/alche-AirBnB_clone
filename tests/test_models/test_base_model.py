#!/usr/bin/python3
"""Defines unit tests for models/base_model.py."""
import os
import unittest
from datetime import datetime
from time import sleep
from models import storage
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Unit tests for the BaseModel class."""

    def setUp(self):
        """Reset storage and remove file.json before each test."""
        storage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation_no_args(self):
        """Test instantiation without arguments sets id and timestamps."""
        m = BaseModel()
        self.assertIsInstance(m, BaseModel)
        self.assertIsInstance(m.id, str)
        self.assertIsInstance(m.created_at, datetime)
        self.assertIsInstance(m.updated_at, datetime)
        self.assertIn("BaseModel." + m.id, storage.all())

    def test_unique_ids(self):
        """Test that two BaseModel instances get distinct UUIDs."""
        m1 = BaseModel()
        m2 = BaseModel()
        self.assertNotEqual(m1.id, m2.id)

    def test_str_representation(self):
        """Test the __str__ output format."""
        m = BaseModel()
        expected = "[BaseModel] ({}) {}".format(m.id, m.__dict__)
        self.assertEqual(str(m), expected)

    def test_save_updates_and_persists(self):
        """Test save() updates updated_at and writes to file.json."""
        m = BaseModel()
        old_updated = m.updated_at
        sleep(0.01)
        m.save()
        self.assertGreater(m.updated_at, old_updated)
        self.assertTrue(os.path.exists("file.json"))

    def test_to_dict_contents(self):
        """Test to_dict() returns ISO strings and __class__ key."""
        m = BaseModel()
        m.name = "My First Model"
        m.my_number = 89
        d = m.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertEqual(d["id"], m.id)
        self.assertEqual(d["name"], "My First Model")
        self.assertEqual(d["my_number"], 89)
        self.assertEqual(d["created_at"], m.created_at.isoformat())
        self.assertEqual(d["updated_at"], m.updated_at.isoformat())

    def test_instantiation_from_kwargs(self):
        """Test recreating a BaseModel instance from kwargs."""
        m1 = BaseModel()
        m1.name = "My_First_Model"
        m1.my_number = 89
        m2 = BaseModel(**m1.to_dict())
        self.assertIsNot(m1, m2)
        self.assertEqual(m2.id, m1.id)
        self.assertEqual(m2.name, "My_First_Model")
        self.assertEqual(m2.my_number, 89)
        self.assertEqual(m2.created_at, m1.created_at)
        self.assertEqual(m2.updated_at, m1.updated_at)
        self.assertNotIn("__class__", m2.__dict__)


if __name__ == "__main__":
    unittest.main()
