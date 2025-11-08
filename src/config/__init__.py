# from flask import Flask
# from .app import FlaskEnv


# def initconfig(app: Flask):
#     app.config.update(
#         SQLALCHEMY_DATABASE_URI=FlaskEnv.DATABASE_URI
#     )


import os
from flask import Flask
from .app import FlaskEnv
from dotenv import load_dotenv



def initconfig(app: Flask):
    # Load variables from .env file

    # Set Flask configurations
    app.config.update(
        SQLALCHEMY_DATABASE_URI=FlaskEnv.DATABASE_URI,
        SECRET_KEY=os.getenv("SECRET_KEY")
    )

    # Optional: additional settings
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


