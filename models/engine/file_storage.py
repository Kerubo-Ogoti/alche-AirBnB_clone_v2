#!/usr/bin/python3
"""JSON file storage engine."""

import json
import os


class FileStorage:
    """Serialize instances to and from a JSON file."""

    __file_path = "file.json"
    __objects = {}

    def all(self, cls=None):
        """Return all objects, optionally filtered by class."""
        if cls is None:
            return FileStorage.__objects
        filtered = {}
        for key, obj in FileStorage.__objects.items():
            if isinstance(cls, str):
                if type(obj).__name__ == cls:
                    filtered[key] = obj
            elif isinstance(obj, cls):
                filtered[key] = obj
        return filtered

    def new(self, obj):
        """Add an object to the in-memory dictionary."""
        key = "{}.{}".format(type(obj).__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize objects to the JSON file."""
        data = {}
        for key, obj in FileStorage.__objects.items():
            data[key] = obj.to_dict()
        with open(FileStorage.__file_path, "w", encoding="utf-8") as file:
            json.dump(data, file)

    def delete(self, obj=None):
        """Delete obj from the in-memory dictionary."""
        if obj is None:
            return
        key = "{}.{}".format(type(obj).__name__, obj.id)
        FileStorage.__objects.pop(key, None)

    def reload(self):
        """Deserialize objects from the JSON file."""
        if not os.path.exists(FileStorage.__file_path):
            return
        from models.amenity import Amenity
        from models.base_model import BaseModel
        from models.city import City
        from models.place import Place
        from models.review import Review
        from models.state import State
        from models.user import User

        classes = {
            "BaseModel": BaseModel,
            "Amenity": Amenity,
            "City": City,
            "Place": Place,
            "Review": Review,
            "State": State,
            "User": User,
        }
        try:
            with open(FileStorage.__file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
            for key, value in data.items():
                cls_name = value["__class__"]
                FileStorage.__objects[key] = classes[cls_name](**value)
        except (OSError, json.JSONDecodeError, KeyError):
            return
