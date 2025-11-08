import os
from flask import Flask
from flask_cors import CORS

from src.blueprints import register_blueprints
from src.config import initconfig
from src.database import initdb
from src.models import User, Order, Food, Delivery, Category


def create_app():
    app = Flask(__name__)

    CORS(app, resources={r"/*": {"origins": "*"}})
    initconfig(app)
    initdb(app)
    register_blueprints(app)

    return app
