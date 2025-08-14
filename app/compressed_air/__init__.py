# This file tells Python that the 'compressed_air' directory is a module and defines the Blueprint.
from flask import Blueprint

# A Blueprint is a way to organize a group of related views and other code.
air_bp = Blueprint('compressed_air', __name__, template_folder='../templates')

# The import is at the bottom to avoid circular dependencies.
from . import routes