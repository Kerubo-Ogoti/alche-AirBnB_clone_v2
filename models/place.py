#!/usr/bin/python3
"""Place model."""

import os

from sqlalchemy import Column, Float, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship

from models.base_model import Base, BaseModel


place_amenity = Table(
    "place_amenity",
    Base.metadata,
    Column("place_id", String(60), ForeignKey("places.id"),
           primary_key=True, nullable=False),
    Column("amenity_id", String(60), ForeignKey("amenities.id"),
           primary_key=True, nullable=False),
)


class Place(BaseModel, Base):
    """Represent a place available for rental."""

    __tablename__ = "places"
    city_id = Column(String(60), ForeignKey("cities.id"), nullable=False)
    user_id = Column(String(60), ForeignKey("users.id"), nullable=False)
    name = Column(String(128), nullable=False)
    description = Column(String(1024), nullable=True)
    number_rooms = Column(Integer, nullable=False, default=0)
    number_bathrooms = Column(Integer, nullable=False, default=0)
    max_guest = Column(Integer, nullable=False, default=0)
    price_by_night = Column(Integer, nullable=False, default=0)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)

    if os.getenv("HBNB_TYPE_STORAGE") == "db":
        reviews = relationship(
            "Review", backref="place",
            cascade="all, delete, delete-orphan")
        amenities = relationship(
            "Amenity", secondary=place_amenity,
            back_populates="place_amenities", viewonly=False)
    else:
        amenity_ids = []

        @property
        def amenities(self):
            """Return amenities linked to this place."""
            import models
            from models.amenity import Amenity
            return [obj for obj in models.storage.all(Amenity).values()
                    if obj.id in self.amenity_ids]

        @amenities.setter
        def amenities(self, value):
            """Link an Amenity object to this place."""
            from models.amenity import Amenity
            if isinstance(value, Amenity) and value.id not in self.amenity_ids:
                self.amenity_ids.append(value.id)

        @property
        def reviews(self):
            """Return reviews belonging to this place."""
            import models
            from models.review import Review
            return [obj for obj in models.storage.all(Review).values()
                    if getattr(obj, "place_id", None) == self.id]
