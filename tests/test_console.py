#!/usr/bin/python3
"""Defines unit tests for console.py."""
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage
from models.engine.file_storage import FileStorage


class TestConsole(unittest.TestCase):
    """Unit tests for the HBNBCommand interpreter."""

    CLASSES = [
        "BaseModel",
        "User",
        "State",
        "City",
        "Amenity",
        "Place",
        "Review",
    ]

    def setUp(self):
        """Reset storage before each test without disk I/O."""
        FileStorage._FileStorage__objects.clear()
        self._orig_save = FileStorage.save
        self._orig_reload = FileStorage.reload
        FileStorage.save = lambda self: None
        FileStorage.reload = lambda self: None

    def tearDown(self):
        """Restore FileStorage methods and clear objects."""
        FileStorage.save = self._orig_save
        FileStorage.reload = self._orig_reload
        FileStorage._FileStorage__objects.clear()

    def _run(self, line):
        """Execute a command string and capture stdout."""
        with patch("sys.stdout", new=StringIO()) as buf:
            HBNBCommand().onecmd(line)
            return buf.getvalue()

    def test_quit(self):
        """Test quit exits command loop."""
        with patch("sys.stdout", new=StringIO()):
            self.assertTrue(HBNBCommand().onecmd("quit"))

    def test_EOF(self):
        """Test EOF exits command loop."""
        with patch("sys.stdout", new=StringIO()):
            self.assertTrue(HBNBCommand().onecmd("EOF"))

    def test_help(self):
        """Test help command output."""
        out = self._run("help")
        self.assertIn("quit", out)
        self.assertIn("EOF", out)
        self.assertIn("help", out)

    def test_empty_line(self):
        """Test empty line does nothing."""
        self.assertEqual(self._run(""), "")
        self.assertEqual(self._run("   "), "")

    def test_create_BaseModel(self):
        """Test create BaseModel and error cases."""
        self.assertEqual(
            self._run("create").strip(), "** class name missing **"
        )
        self.assertEqual(
            self._run("create FakeClass").strip(),
            "** class doesn't exist **"
        )
        obj_id = self._run("create BaseModel").strip()
        self.assertTrue(len(obj_id) > 0)
        self.assertIn("BaseModel." + obj_id, storage.all())

    def test_show_BaseModel(self):
        """Test show BaseModel and error cases."""
        self.assertEqual(
            self._run("show").strip(), "** class name missing **"
        )
        self.assertEqual(
            self._run("show FakeClass").strip(),
            "** class doesn't exist **"
        )
        self.assertEqual(
            self._run("show BaseModel").strip(),
            "** instance id missing **"
        )
        self.assertEqual(
            self._run("show BaseModel bad-id").strip(),
            "** no instance found **"
        )
        obj_id = self._run("create BaseModel").strip()
        out = self._run("show BaseModel {}".format(obj_id))
        self.assertIn(obj_id, out)

    def test_destroy_BaseModel(self):
        """Test destroy BaseModel and error cases."""
        self.assertEqual(
            self._run("destroy").strip(), "** class name missing **"
        )
        self.assertEqual(
            self._run("destroy FakeClass").strip(),
            "** class doesn't exist **"
        )
        self.assertEqual(
            self._run("destroy BaseModel").strip(),
            "** instance id missing **"
        )
        self.assertEqual(
            self._run("destroy BaseModel bad-id").strip(),
            "** no instance found **"
        )
        obj_id = self._run("create BaseModel").strip()
        self._run("destroy BaseModel {}".format(obj_id))
        self.assertNotIn("BaseModel." + obj_id, storage.all())

    def test_all_BaseModel(self):
        """Test all and all BaseModel."""
        self.assertEqual(
            self._run("all FakeClass").strip(),
            "** class doesn't exist **"
        )
        obj_id = self._run("create BaseModel").strip()
        self.assertIn(obj_id, self._run("all"))
        self.assertIn(obj_id, self._run("all BaseModel"))

    def test_update_BaseModel(self):
        """Test update BaseModel and error cases."""
        self.assertEqual(
            self._run("update").strip(), "** class name missing **"
        )
        self.assertEqual(
            self._run("update FakeClass").strip(),
            "** class doesn't exist **"
        )
        self.assertEqual(
            self._run("update BaseModel").strip(),
            "** instance id missing **"
        )
        self.assertEqual(
            self._run("update BaseModel bad-id").strip(),
            "** no instance found **"
        )
        obj_id = self._run("create BaseModel").strip()
        self.assertEqual(
            self._run("update BaseModel {}".format(obj_id)).strip(),
            "** attribute name missing **"
        )
        self.assertEqual(
            self._run("update BaseModel {} name".format(obj_id)).strip(),
            "** value missing **"
        )
        self._run('update BaseModel {} name "Test"'.format(obj_id))
        self.assertEqual(
            storage.all()["BaseModel." + obj_id].name, "Test"
        )

    def test_dot_all(self):
        """Test <Class>.all() for all classes."""
        for cls in self.CLASSES:
            obj_id = self._run("create {}".format(cls)).strip()
            self.assertIn(obj_id, self._run("{}.all()".format(cls)))

    def test_dot_count(self):
        """Test <Class>.count() for all classes."""
        for cls in self.CLASSES:
            self.assertEqual(
                self._run("{}.count()".format(cls)).strip(), "0"
            )
            self._run("create {}".format(cls))
            self.assertEqual(
                self._run("{}.count()".format(cls)).strip(), "1"
            )

    def test_dot_show(self):
        """Test <Class>.show(id) for all classes."""
        for cls in self.CLASSES:
            obj_id = self._run("create {}".format(cls)).strip()
            cmd = '{}.show("{}")'.format(cls, obj_id)
            self.assertIn(obj_id, self._run(cmd))
            err = self._run('{}.show("missing")'.format(cls)).strip()
            self.assertEqual(err, "** no instance found **")

    def test_dot_destroy(self):
        """Test <Class>.destroy(id) for all classes."""
        for cls in self.CLASSES:
            obj_id = self._run("create {}".format(cls)).strip()
            self._run('{}.destroy("{}")'.format(cls, obj_id))
            self.assertNotIn("{}.{}".format(cls, obj_id), storage.all())
            err = self._run('{}.destroy("missing")'.format(cls)).strip()
            self.assertEqual(err, "** no instance found **")

    def test_dot_update_attr_value(self):
        """Test <Class>.update(id, attr, val) for all classes."""
        for cls in self.CLASSES:
            obj_id = self._run("create {}".format(cls)).strip()
            cmd = '{}.update("{}", "first_name", "Betty")'.format(
                cls, obj_id
            )
            self._run(cmd)
            key = "{}.{}".format(cls, obj_id)
            self.assertEqual(storage.all()[key].first_name, "Betty")

    def test_dot_update_dict(self):
        """Test <Class>.update(id, dict) for all classes."""
        for cls in self.CLASSES:
            obj_id = self._run("create {}".format(cls)).strip()
            cmd = '{}.update("{}", {{"first_name": "John", "age": 89}})'.format(
                cls, obj_id
            )
            self._run(cmd)
            obj = storage.all()["{}.{}".format(cls, obj_id)]
            self.assertEqual(obj.first_name, "John")
            self.assertEqual(obj.age, 89)


if __name__ == "__main__":
    unittest.main()
