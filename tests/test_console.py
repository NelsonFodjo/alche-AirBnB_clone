#!/usr/bin/python3
"""Defines unit tests for console.py."""
import os
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage


class TestConsole(unittest.TestCase):
    """Unit tests for the HBNBCommand interpreter."""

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
        """Execute a single command and capture stdout."""
        with patch("sys.stdout", new=StringIO()) as out:
            HBNBCommand().onecmd(cmd_str)
            return out.getvalue()

    def test_quit_and_eof(self):
        """Test quit and EOF commands."""
        cli = HBNBCommand()
        self.assertTrue(cli.onecmd("quit"))
        with patch("sys.stdout", new=StringIO()):
            self.assertTrue(cli.onecmd("EOF"))

    def test_emptyline(self):
        """Test empty line produces no output."""
        self.assertEqual(self.run_cmd(""), "")
        self.assertEqual(self.run_cmd("   "), "")

    def test_create_errors_and_success(self):
        """Test create error messages and instance creation."""
        self.assertEqual(
            self.run_cmd("create").strip(),
            "** class name missing **"
        )
        self.assertEqual(
            self.run_cmd("create MyModel").strip(),
            "** class doesn't exist **"
        )
        obj_id = self.run_cmd("create BaseModel").strip()
        self.assertTrue(len(obj_id) > 0)
        self.assertIn("BaseModel." + obj_id, storage.all())

    def test_show_all_destroy_and_count(self):
        """Test show, all, count, and destroy in both syntaxes."""
        obj_id = self.run_cmd("create User").strip()
        shown = self.run_cmd("show User {}".format(obj_id))
        self.assertIn(obj_id, shown)

        dot_shown = self.run_cmd('User.show("{}")'.format(obj_id))
        self.assertIn(obj_id, dot_shown)

        all_out = self.run_cmd("all User")
        self.assertIn(obj_id, all_out)

        dot_all = self.run_cmd("User.all()")
        self.assertIn(obj_id, dot_all)

        count_out = self.run_cmd("User.count()").strip()
        self.assertEqual(count_out, "1")

        self.run_cmd('User.destroy("{}")'.format(obj_id))
        self.assertEqual(self.run_cmd("User.count()").strip(), "0")
        self.assertEqual(
            self.run_cmd("show User {}".format(obj_id)).strip(),
            "** no instance found **"
        )

    def test_update_and_dict_update(self):
        """Test update via space syntax, dot syntax, and dictionary syntax."""
        obj_id = self.run_cmd("create User").strip()
        self.run_cmd('update User {} first_name "Betty"'.format(obj_id))
        self.run_cmd(
            'User.update("{}", "age", 89)'.format(obj_id)
        )
        obj = storage.all()["User." + obj_id]
        self.assertEqual(obj.first_name, "Betty")
        self.assertEqual(obj.age, 89)

        self.run_cmd(
            'User.update("{}", {{"first_name": "John", "age": 25}})'.format(
                obj_id
            )
        )
        self.assertEqual(obj.first_name, "John")
        self.assertEqual(obj.age, 25)


if __name__ == "__main__":
    unittest.main()
