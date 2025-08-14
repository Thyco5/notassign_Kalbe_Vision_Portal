# This file initializes our Flask application and brings together all the components (Blueprints).
from flask import Flask, render_template

def create_app():
    app = Flask(__name__)

    # This is the main homepage route.
    @app.route('/')
    def index():
        return render_template('index.html')

    # This is the placeholder for our future WWTP module.
    @app.route('/wwtp')
    def wwtp():
        return "<h1>WWTP Module - Coming Soon!</h1>"

    # Import and register the Blueprint from the wtp folder
    from .wtp import wtp_bp
    app.register_blueprint(wtp_bp, url_prefix='/wtp')

    # Import and register the Blueprint from the compressed_air folder
    from .compressed_air import air_bp
    app.register_blueprint(air_bp, url_prefix='/air')

    return app