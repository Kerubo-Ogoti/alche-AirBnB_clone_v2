#!/usr/bin/python3
"""SQLAlchemy database storage engine."""

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker


class DBStorage:
    """Store and retrieve objects using MySQL and SQLAlchemy."""

    __engine = None
    __session = None

    def __init__(self):
        """Initialize the MySQL engine."""
        user = os.getenv("HBNB_MYSQL_USER")
        password = os.getenv("HBNB_MYSQL_PWD")
        host = os.getenv("HBNB_MYSQL_HOST")
        database = os.getenv("HBNB_MYSQL_DB")
        try:
            import MySQLdb  # noqa: F401
            dialect = "mysql+mysqldb"
        except ImportError:
            dialect = "mysql+pymysql"
        url = "{}://{}:{}@{}/{}".format(
            dialect, user, password, host, database)
        self.__engine = create_engine(url, pool_pre_ping=True)

    def all(self, cls=None):
        """Return objects from the database."""
        from models.amenity import Amenity
        from models.city import City
        from models.place import Place
        from models.review import Review
        from models.state import State
        from models.user import User

        classes = (User, State, City, Amenity, Place, Review)
        objects = {}
        if cls is not None:
            if isinstance(cls, str):
                classes = tuple(
                    item for item in classes if item.__name__ == cls)
            else:
                classes = (cls,)
        for model in classes:
            for obj in self.__session.query(model).all():
                key = "{}.{}".format(type(obj).__name__, obj.id)
                objects[key] = obj
        return objects

    def new(self, obj):
        """Add an object to the current session."""
        self.__session.add(obj)

    def save(self):
        """Commit current session changes."""
        self.__session.commit()

    def delete(self, obj=None):
        """Delete an object from the current session."""
        if obj is not None:
            self.__session.delete(obj)
            self.__session.commit()

    def reload(self):
        """Create tables and initialize a thread-safe session."""
        from models.amenity import Amenity
        from models.city import City
        from models.place import Place
        from models.review import Review
        from models.state import State
        from models.user import User
        from models.base_model import Base

        if os.getenv("HBNB_ENV") == "test":
            Base.metadata.drop_all(self.__engine)
        Base.metadata.create_all(self.__engine)
        factory = sessionmaker(bind=self.__engine, expire_on_commit=False)
        self.__session = scoped_session(factory)
