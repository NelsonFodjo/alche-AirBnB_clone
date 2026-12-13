#!/usr/bin/python3
"""Defines the HBNBCommand command interpreter."""
import cmd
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

        attr_name = args[2]
        raw_val = args[3]
        if attr_name in ("id", "created_at", "updated_at"):
            return

        if hasattr(obj, attr_name):
            attr_type = type(getattr(obj, attr_name))
            if attr_type is not str:
                try:
                    raw_val = attr_type(raw_val)
                except (ValueError, TypeError):
                    pass
        else:
            try:
                raw_val = int(raw_val)
            except ValueError:
                try:
                    raw_val = float(raw_val)
                except ValueError:
                    pass

        setattr(obj, attr_name, raw_val)
        obj.save()


if __name__ == "__main__":
    HBNBCommand().cmdloop()
