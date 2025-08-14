# This file will define the URLs (routes) for the Compressed Air section of our site.
from flask import render_template
from . import air_bp

# The main page for the Compressed Air section.
@air_bp.route('/')
def air_index():
    # For now, this is just a placeholder.
    # In the real version, this is where we would query the database for machines.
    return "<h1>Compressed Air Module - Coming Soon!</h1>"