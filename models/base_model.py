#!/usr/bin/python3
"""Base model shared by all HBNB classes."""

import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class BaseModel:
    """Define fields and common behavior for all models."""

    id = Column(String(60), primary_key=True, nullable=False,
                default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow,
                        onupdate=datetime.utcnow)

    def __init__(self, *args, **kwargs):
        """Initialize a model from keyword arguments or defaults."""
        if kwargs:
            for key, value in kwargs.items():
                if key not in ("__class__", "_sa_instance_state"):
                    if key in ("created_at", "updated_at"):
                        if isinstance(value, str):
                            value = datetime.fromisoformat(value)
                    setattr(self, key, value)
        if "id" not in self.__dict__ or self.id is None:
            self.id = str(uuid.uuid4())
        if ("created_at" not in self.__dict__ or
                self.created_at is None):
            self.created_at = datetime.utcnow()
        if ("updated_at" not in self.__dict__ or
                self.updated_at is None):
            self.updated_at = datetime.utcnow()

    def __str__(self):
        """Return a readable representation of the instance."""
        data = self.__dict__.copy()
        data.pop("_sa_instance_state", None)
        return "[{}] ({}) {}".format(
            type(self).__name__, self.id, data)

    def save(self):
        """Persist the instance."""
        self.updated_at = datetime.utcnow()
        import models
        models.storage.new(self)
        models.storage.save()

    def delete(self):
        """Delete the instance from storage."""
        import models
        models.storage.delete(self)

    def to_dict(self):
        """Return a dictionary representation of the instance."""
        data = self.__dict__.copy()
        data.pop("_sa_instance_state", None)
        data["__class__"] = type(self).__name__
        for key, value in data.items():
            if isinstance(value, datetime):
                data[key] = value.isoformat()
        return data
