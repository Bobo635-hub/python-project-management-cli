import argparse

from models.user import User
from models.project import Project
from models.task import Task

from utils.file_handler import (
    initialize_database,
    serialize_data,
    save_data,
    deserialize_data
)

def save_application_data():
    """Save all application objects to the JSON database."""
    data = serialize_data()
    save_data(data)
    