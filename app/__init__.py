import os
from flask import Flask
from dotenv import load_dotenv


def create_app(test_config=None):
    load_dotenv()
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.getenv('SECRET_KEY', 'development-only-change-me'),
        DEBUG=os.getenv('FLASK_DEBUG', '0').lower() in {'1', 'true', 'yes'},
    )
    if test_config:
        app.config.update(test_config)
    from app.routes import bp
    app.register_blueprint(bp)
    return app
