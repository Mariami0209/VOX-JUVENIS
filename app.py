from flask import Flask
from config import Config
from ext import db, login_manager
from routes import init_routes

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    init_routes(app)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
