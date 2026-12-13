#!/usr/bin/python3
"""Defines comprehensive unit tests for console.py."""
import os
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage

CLASSES = [
    "BaseModel",
    "User",
    "State",
    "City",
    "Amenity",
    "Place",
    "Review",
]


class TestConsole(unittest.TestCase):
    """Unit tests for all features of HBNBCommand."""

    def setUp(self):
        """Reset storage and remove file.json before each test."""
        storage.all().clear()
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def run_cmd(self, cmd_str):
        """Run one command on HBNBCommand and return captured stdout."""
        with patch("sys.stdout", new=StringIO()) as out:
            HBNBCommand().onecmd(cmd_str)
            return out.getvalue()

    def test_quit(self):
        """Test quit command returns True."""
        cli = HBNBCommand()
        self.assertTrue(cli.onecmd("quit"))

    def test_eof(self):
        """Test EOF command returns True."""
        cli = HBNBCommand()
        with patch("sys.stdout", new=StringIO()):
            self.assertTrue(cli.onecmd("EOF"))

    def test_help(self):
        """Test help and help <topic> outputs."""
        out = self.run_cmd("help")
        for cmd_name in ("quit", "EOF", "help", "create", "show",
                         "destroy", "all", "update", "count"):
            self.assertIn(cmd_name, out)
        self.assertTrue(len(self.run_cmd("help quit").strip()) > 0)
        self.assertTrue(len(self.run_cmd("help show").strip()) > 0)

    def test_empty_line(self):
        """Test empty line produces no output."""
        self.assertEqual(self.run_cmd(""), "")
        self.assertEqual(self.run_cmd("   \t  "), "")

    def test_create_all_classes(self):
        """Test create for BaseModel and all model classes."""
        self.assertEqual(
            self.run_cmd("create").strip(), "** class name missing **"
        )
        self.assertEqual(
            self.run_cmd("create MyModel").strip(), "** class doesn't exist **"
        )
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            self.assertTrue(len(obj_id) > 0)
            self.assertIn("{}.{}".format(cls_name, obj_id), storage.all())

    def test_show_all_classes(self):
        """Test show <ClassName> <id> and error cases."""
        self.assertEqual(
            self.run_cmd("show").strip(), "** class name missing **"
        )
        self.assertEqual(
            self.run_cmd("show MyModel").strip(), "** class doesn't exist **"
        )
        self.assertEqual(
            self.run_cmd("show BaseModel").strip(), "** instance id missing **"
        )
        self.assertEqual(
            self.run_cmd("show BaseModel 1234-5678").strip(),
            "** no instance found **"
        )
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            out = self.run_cmd("show {} {}".format(cls_name, obj_id))
            self.assertIn("[{}] ({})".format(cls_name, obj_id), out)

    def test_destroy_all_classes(self):
        """Test destroy <ClassName> <id> and error cases."""
        self.assertEqual(
            self.run_cmd("destroy").strip(), "** class name missing **"
        )
        self.assertEqual(
            self.run_cmd("destroy MyModel").strip(),
            "** class doesn't exist **"
        )
        self.assertEqual(
            self.run_cmd("destroy BaseModel").strip(),
            "** instance id missing **"
        )
        self.assertEqual(
            self.run_cmd("destroy BaseModel 1234-5678").strip(),
            "** no instance found **"
        )
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            self.run_cmd("destroy {} {}".format(cls_name, obj_id))
            self.assertNotIn(
                "{}.{}".format(cls_name, obj_id), storage.all()
            )

    def test_all_command_all_classes(self):
        """Test all and all <ClassName> and error cases."""
        self.assertEqual(
            self.run_cmd("all MyModel").strip(), "** class doesn't exist **"
        )
        ids = {}
        for cls_name in CLASSES:
            ids[cls_name] = self.run_cmd("create {}".format(cls_name)).strip()

        all_out = self.run_cmd("all")
        for cls_name, obj_id in ids.items():
            self.assertIn(obj_id, all_out)

        for cls_name, obj_id in ids.items():
            cls_out = self.run_cmd("all {}".format(cls_name))
            self.assertIn(obj_id, cls_out)

    def test_update_command_all_classes(self):
        """Test update <ClassName> <id> <attr> <val> and error cases."""
        self.assertEqual(
            self.run_cmd("update").strip(), "** class name missing **"
        )
        self.assertEqual(
            self.run_cmd("update MyModel").strip(),
            "** class doesn't exist **"
        )
        self.assertEqual(
            self.run_cmd("update BaseModel").strip(),
            "** instance id missing **"
        )
        self.assertEqual(
            self.run_cmd("update BaseModel 1234-5678").strip(),
            "** no instance found **"
        )
        obj_id = self.run_cmd("create BaseModel").strip()
        self.assertEqual(
            self.run_cmd("update BaseModel {}".format(obj_id)).strip(),
            "** attribute name missing **"
        )
        self.assertEqual(
            self.run_cmd(
                "update BaseModel {} first_name".format(obj_id)
            ).strip(),
            "** value missing **"
        )

        for cls_name in CLASSES:
            cid = self.run_cmd("create {}".format(cls_name)).strip()
            self.run_cmd(
                'update {} {} name "TestVal"'.format(cls_name, cid)
            )
            obj = storage.all()["{}.{}".format(cls_name, cid)]
            self.assertEqual(obj.name, "TestVal")

    def test_dot_all_all_classes(self):
        """Test <ClassName>.all() for all classes."""
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            out = self.run_cmd("{}.all()".format(cls_name))
            self.assertIn(obj_id, out)

    def test_dot_count_all_classes(self):
        """Test <ClassName>.count() for all classes."""
        for cls_name in CLASSES:
            self.assertEqual(
                self.run_cmd("{}.count()".format(cls_name)).strip(), "0"
            )
            self.run_cmd("create {}".format(cls_name))
            self.run_cmd("create {}".format(cls_name))
            self.assertEqual(
                self.run_cmd("{}.count()".format(cls_name)).strip(), "2"
            )

    def test_dot_show_all_classes(self):
        """Test <ClassName>.show("id") for all classes."""
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            out = self.run_cmd('{}.show("{}")'.format(cls_name, obj_id))
            self.assertIn("[{}] ({})".format(cls_name, obj_id), out)
            err = self.run_cmd('{}.show("nonexistent-id")'.format(cls_name))
            self.assertEqual(err.strip(), "** no instance found **")

    def test_dot_destroy_all_classes(self):
        """Test <ClassName>.destroy("id") for all classes."""
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            self.run_cmd('{}.destroy("{}")'.format(cls_name, obj_id))
            self.assertNotIn(
                "{}.{}".format(cls_name, obj_id), storage.all()
            )
            err = self.run_cmd('{}.destroy("nonexistent-id")'.format(cls_name))
            self.assertEqual(err.strip(), "** no instance found **")

    def test_dot_update_string_all_classes(self):
        """Test <ClassName>.update("id", "attr", "val") for all classes."""
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            self.run_cmd(
                '{}.update("{}", "first_name", "Betty")'.format(
                    cls_name, obj_id
                )
            )
            obj = storage.all()["{}.{}".format(cls_name, obj_id)]
            self.assertEqual(obj.first_name, "Betty")

    def test_dot_update_dict_all_classes(self):
        """Test <ClassName>.update("id", {...}) for all classes."""
        for cls_name in CLASSES:
            obj_id = self.run_cmd("create {}".format(cls_name)).strip()
            self.run_cmd(
                '{}.update("{}", {{"first_name": "John", "age": 89}})'.format(
                    cls_name, obj_id
                )
            )
            obj = storage.all()["{}.{}".format(cls_name, obj_id)]
            self.assertEqual(obj.first_name, "John")
            self.assertEqual(obj.age, 89)


if __name__ == "__main__":
    unittest.main()
