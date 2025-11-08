import bcrypt
import jwt
import datetime
from flask import current_app
from src.models.user import User, User_Role
from src.database import db

class UserHandler:

    def register_user(self, username, email, password):
        # Check if user already exists
        existing_user = db.session.query(User).filter_by(email=email).first()
        if existing_user:
            return {"status": False, "message": "Email already registered"}, 200

        # Hash password
        hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        # Create new user
        new_user = User(
            username=username,
            email=email,
            password=hashed_pw.decode('utf-8'),  # Store as string
            cartdata={},  # default empty object
            # user_role - set to default USER
        )
        db.session.add(new_user)
        db.session.commit()

        return {"status": True, "message": "User registered successfully"}, 201










    # login user method----
    def login_user(self, email, password):
        user = db.session.query(User).filter_by(email=email).first()
        if not user:
            return {"status": False, "message": "User doesnt exist"}, 401

        # Check password
        if not bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
            return {"status": False, "message": "Invalid email or password"}, 401

        # Generate JWT token
        token = jwt.encode({
            "user_id": user.user_id,
            "email": user.email,
            "role": user.user_role,
            "cartdata": user.cartdata,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
        }, current_app.config['SECRET_KEY'], algorithm="HS256")

        # Set up Secret key in .env. If you don’t do this, your SECRET_KEY will be missing or hardcoded, which is risky — especially if your code is public.

        return {
            "status": True,
            "message": "Login successful",
            "token": token
        }, 200
