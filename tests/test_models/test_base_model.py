#!/usr/bin/python3
"""Tests for BaseModel and file storage."""

import os
import tempfile
import unittest

from models import storage
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestBaseModel(unittest.TestCase):
    """Test common BaseModel behavior."""

    def setUp(self):
        """Use an isolated JSON file for each test."""
        self.temp = tempfile.NamedTemporaryFile(delete=False)
        self.temp.close()
        FileStorage._FileStorage__file_path = self.temp.name
        FileStorage._FileStorage__objects = {}

    def tearDown(self):
        """Remove the temporary JSON file."""
        os.unlink(self.temp.name)

    def test_attributes_and_dict(self):
        """BaseModel should initialize and serialize common attributes."""
        obj = BaseModel(name="test")
        obj.save()
        data = obj.to_dict()
        self.assertEqual(data["name"], "test")
        self.assertNotIn("_sa_instance_state", data)
        self.assertIn("id", data)

    def test_delete(self):
        """Delete should remove an object from storage."""
        obj = BaseModel()
        storage.new(obj)
        obj.delete()
        self.assertNotIn("BaseModel." + obj.id, storage.all())


if __name__ == "__main__":
    unittest.main()
