# This is the main entry point to start our web application.
from app import create_app

app = create_app()

if __name__ == '__main__':
    # debug=True will auto-reload the server when you save a file.
    app.run(debug=True)