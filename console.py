#!/usr/bin/python3
"""Command-line interpreter for the HBNB project."""

import cmd
import re
import shlex

from models import storage
from models.amenity import Amenity
from models.base_model import BaseModel
from models.city import City
from models.place import Place
from models.review import Review
from models.state import State
from models.user import User


class HBNBCommand(cmd.Cmd):
    """AirBnB command-line interpreter."""

    prompt = "(hbnb) "
    classes = {
        "BaseModel": BaseModel,
        "User": User,
        "State": State,
        "City": City,
        "Amenity": Amenity,
        "Place": Place,
        "Review": Review,
    }

    def do_EOF(self, arg):
        """Exit when end of file is reached."""
        print()
        return True

    def do_quit(self, arg):
        """Exit the command interpreter."""
        return True

    def emptyline(self):
        """Do not execute anything for an empty line."""
        return False

    def do_create(self, arg):
        """Create an instance: create <Class> <key=value> ..."""
        if not arg:
            print("** class name missing **")
            return
        class_match = re.match(r"(\S+)", arg)
        if not class_match:
            print("** class name missing **")
            return
        class_name = class_match.group(1)
        if class_name not in self.classes:
            print("** class doesn't exist **")
            return

        kwargs = {}
        parameters = re.findall(
            r'([A-Za-z_][A-Za-z0-9_]*)=("(?:\\.|[^"])*"|[^\s]+)',
            arg[len(class_name):])
        for key, value in parameters:
            if not key:
                continue
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1].replace('\\"', '"').replace("_", " ")
            elif re.fullmatch(r"[+-]?\d+", value):
                value = int(value)
            elif re.fullmatch(r"[+-]?(?:\d+\.\d*|\d*\.\d+)", value):
                value = float(value)
            else:
                continue
            kwargs[key] = value

        instance = self.classes[class_name](**kwargs)
        instance.save()
        print(instance.id)

    def do_show(self, arg):
        """Print an instance: show <Class> <id>."""
        parts = arg.split()
        if not parts:
            print("** class name missing **")
            return
        if parts[0] not in self.classes:
            print("** class doesn't exist **")
            return
        if len(parts) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(parts[0], parts[1])
        obj = storage.all().get(key)
        print(obj if obj else "** no instance found **")

    def do_destroy(self, arg):
        """Delete an instance: destroy <Class> <id>."""
        parts = arg.split()
        if not parts:
            print("** class name missing **")
            return
        if parts[0] not in self.classes:
            print("** class doesn't exist **")
            return
        if len(parts) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(parts[0], parts[1])
        obj = storage.all().get(key)
        if obj:
            obj.delete()
        else:
            print("** no instance found **")

    def do_all(self, arg):
        """Print instances, optionally filtered by class."""
        if arg and arg not in self.classes:
            print("** class doesn't exist **")
            return
        cls = self.classes.get(arg) if arg else None
        objects = storage.all(cls).values()
        print([str(obj) for obj in objects])

    def do_update(self, arg):
        """Update an instance: update <Class> <id> <key> <value>."""
        parts = shlex.split(arg)
        if not parts:
            print("** class name missing **")
            return
        if parts[0] not in self.classes:
            print("** class doesn't exist **")
            return
        if len(parts) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(parts[0], parts[1])
        obj = storage.all().get(key)
        if not obj:
            print("** no instance found **")
            return
        if len(parts) < 3:
            print("** attribute name missing **")
            return
        if len(parts) < 4:
            print("** value missing **")
            return
        value = parts[3]
        if hasattr(obj, "__table__"):
            for column in obj.__table__.columns:
                if column.name == parts[2]:
                    try:
                        value = column.type.python_type(value)
                    except (TypeError, ValueError):
                        pass
                    break
        setattr(obj, parts[2], value)
        obj.save()

    def default(self, line):
        """Support <Class>.all(), .count(), .show(), .destroy(), .update()."""
        match = re.fullmatch(r"(\w+)\.(\w+)\((.*)\)", line)
        if not match:
            print("*** Unknown syntax: {}".format(line))
            return
        class_name, command, raw = match.groups()
        if class_name not in self.classes:
            print("*** Unknown syntax: {}".format(line))
            return
        if command == "all":
            self.do_all(class_name)
        elif command == "count":
            print(len(storage.all(self.classes[class_name])))
        elif command in ("show", "destroy"):
            self.onecmd("{} {} {}".format(
                "show" if command == "show" else "destroy",
                class_name,
                raw.strip('"')))
        elif command == "update":
            fields = shlex.split(raw)
            if len(fields) >= 3:
                self.onecmd("update {} {} {} {}".format(
                    class_name, fields[0], fields[1],
                    shlex.quote(fields[2])))


if __name__ == "__main__":
    HBNBCommand().cmdloop()
