import os
from werkzeug.utils import secure_filename
from flask import jsonify, current_app

from src.database import db
from src.models.food import Food


class FoodAddHandler:
    def __init__(self):
        self.session = db.session()

    def add(self, request):
            try:
                # to add the pictures in the folder
                # ✅ Use current_app.config, not app.config (app is undefined here)
                upload_folder = current_app.config.get('UPLOAD_FOLDER' ,'src/assets')
                os.makedirs(upload_folder, exist_ok=True)

                # Get form data
                name = request.form.get('name')
                price = request.form.get('price')
                category_id = request.form.get('category_id')
                description = request.form.get('description', '')

                # Validate required fields
                if not name or not price or not category_id:
                    raise ValueError("Missing required fields: name, price, or category_id")

                # Handle image upload
                image = request.files.get('image')
                # image = ''
                if image and image.filename != '':
                    filename = secure_filename(image.filename)
                    image_path = os.path.join(upload_folder, filename)
                    image.save(image_path)
                    # image_url = f'/assets/{filename}'  # assuming static files served from /assets
                    image = f'{filename}'  # assuming static files served from /assets

                # Create Food object
                food_item = Food(
                    name=name,
                    price=price,
                    description=description,
                    image=image,
                    category_id=category_id
                )

                self.session.add(food_item)
                self.session.commit()

                return {
                    "status": True,
                    "error": 0,
                    "message": "Food item added successfully",
                    "data": {
                        "food_id": food_item.food_id,
                        "name": food_item.name,
                        "image": food_item.image
                    }
                }

            except Exception as e:
                self.session.rollback()
                return {
                    "status": False,
                    "error": 1,
                    "message": f"Food item creation failed: {str(e)}",
                    "data": {}
                }

