#!/usr/bin/python3
"""Defines the HBNBCommand command interpreter."""
import ast
import cmd
import re
import shlex
from models import storage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class HBNBCommand(cmd.Cmd):
    """Command interpreter for managing AirBnB clone objects."""

    prompt = "(hbnb) "
    CLASSES = {
        "BaseModel": BaseModel,
        "User": User,
        "State": State,
        "City": City,
        "Amenity": Amenity,
        "Place": Place,
        "Review": Review,
    }

    def emptyline(self):
        """Do nothing when an empty line is entered."""
        pass

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, arg):
        """EOF command to exit the program."""
        print()
        return True

    def _apply_update(self, obj, attr_name, raw_val):
        """Cast and set a single attribute on an instance."""
        if attr_name in ("id", "created_at", "updated_at"):
            return

        if hasattr(obj, attr_name):
            attr_type = type(getattr(obj, attr_name))
            if attr_type is not str and not isinstance(raw_val, (int, float)):
                try:
                    raw_val = attr_type(raw_val)
                except (ValueError, TypeError):
                    pass
        elif not isinstance(raw_val, (int, float)):
            try:
                raw_val = int(raw_val)
            except ValueError:
                try:
                    raw_val = float(raw_val)
                except ValueError:
                    pass

        setattr(obj, attr_name, raw_val)

    def do_create(self, arg):
        """Create a new instance of a class, save it, and print its id."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        instance = self.CLASSES[cls_name]()
        instance.save()
        print(instance.id)

    def do_show(self, arg):
        """Print the string representation of an instance by class and id."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(cls_name, args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        print(obj)

    def do_destroy(self, arg):
        """Delete an instance by class and id and save changes."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(cls_name, args[1])
        objects = storage.all()
        if key not in objects:
            print("** no instance found **")
            return
        del objects[key]
        storage.save()

    def do_all(self, arg):
        """Print string representations of all instances or by class."""
        args = shlex.split(arg)
        objects = storage.all()
        if not args:
            print([str(obj) for obj in objects.values()])
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        print([
            str(obj) for obj in objects.values()
            if obj.__class__.__name__ == cls_name
        ])

    def do_count(self, arg):
        """Count the number of instances of a given class."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        count = sum(
            1 for obj in storage.all().values()
            if obj.__class__.__name__ == cls_name
        )
        print(count)

    def do_update(self, arg):
        """Update an instance attribute by class name, id, attr, and value."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(cls_name, args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return

        self._apply_update(obj, args[2], args[3])
        obj.save()

    def default(self, line):
        """Parse <class name>.<method>(<args>) syntax."""
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\.([a-z_]+)\((.*)\)$",
                         line.strip())
        if not match:
            super().default(line)
            return

        cls_name, method, raw_args = match.groups()
        if method == "all":
            self.do_all(cls_name)
        elif method == "count":
            self.do_count(cls_name)
        elif method == "show":
            obj_id = raw_args.strip().strip('"').strip("'")
            self.do_show("{} {}".format(cls_name, obj_id))
        elif method == "destroy":
            obj_id = raw_args.strip().strip('"').strip("'")
            self.do_destroy("{} {}".format(cls_name, obj_id))
        elif method == "update":
            self._handle_dot_update(cls_name, raw_args)
        else:
            super().default(line)

    def _handle_dot_update(self, cls_name, raw_args):
        """Handle <Class>.update(<id>, ...) calls including dict syntax."""
        dict_match = re.match(
            r'^["\']?([^,"\']+)["\']?\s*,\s*(\{.*\})\s*$',
            raw_args.strip()
        )
        if dict_match:
            obj_id, dict_str = dict_match.groups()
            if cls_name not in self.CLASSES:
                print("** class doesn't exist **")
                return
            key = "{}.{}".format(cls_name, obj_id.strip())
            obj = storage.all().get(key)
            if obj is None:
                print("** no instance found **")
                return
            try:
                updates = ast.literal_eval(dict_str)
            except (ValueError, SyntaxError):
                return
            if isinstance(updates, dict):
                for attr_name, val in updates.items():
                    self._apply_update(obj, str(attr_name), val)
                obj.save()
            return

        parts = [p.strip() for p in raw_args.split(",")]
        if not parts or parts[0] == "":
            self.do_update(cls_name)
            return
        obj_id = parts[0].strip('"').strip("'")
        if len(parts) < 2 or parts[1] == "":
            self.do_update("{} {}".format(cls_name, obj_id))
            return
        attr_name = parts[1].strip('"').strip("'")
        if len(parts) < 3 or parts[2] == "":
            self.do_update("{} {} {}".format(cls_name, obj_id, attr_name))
            return
        attr_val = parts[2].strip('"').strip("'")
        self.do_update(
            '{} {} {} "{}"'.format(cls_name, obj_id, attr_name, attr_val)
        )


if __name__ == "__main__":
    HBNBCommand().cmdloop()
