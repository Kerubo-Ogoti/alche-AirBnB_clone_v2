#!/usr/bin/python3
"""State model."""

import os

from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from models.base_model import Base, BaseModel


class State(BaseModel, Base):
    """Represent a state."""

    __tablename__ = "states"
    name = Column(String(128), nullable=False)

    if os.getenv("HBNB_TYPE_STORAGE") == "db":
        cities = relationship(
            "City", backref="state", cascade="all, delete, delete-orphan")
    else:
        @property
        def cities(self):
            """Return cities belonging to this state."""
            import models
            from models.city import City
            return [obj for obj in models.storage.all(City).values()
                    if getattr(obj, "state_id", None) == self.id]
