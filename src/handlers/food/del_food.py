import os
from flask import current_app
from src.database import db
from src.models.food import Food

class FoodRemoveHandler:
    def __init__(self):
        self.session = db.session()

    def remove(self, food_id):
        try:
            food_item = self.session.get(Food, food_id)
            if not food_item:
                return {
                    "status": False,
                    "error": 1,
                    "message": f"No food item found with id {food_id}",
                    "data": {}
                }, 404

            # Delete associated image file if exists
            image_url = food_item.image or ""
            if image_url:
                filename = os.path.basename(image_url)  # handles "/assets/foo.png" or "foo.png"
                upload_folder = current_app.config.get("UPLOAD_FOLDER", "src/assets")
                image_path = os.path.join(upload_folder, filename)
                try:
                    if os.path.isfile(image_path):
                        os.remove(image_path)
                except Exception as file_err:
                    # Log warning, but continue with deletion
                    print(f"Warning: failed to remove image {image_path}: {file_err}")

            # Delete DB record
            self.session.delete(food_item)
            self.session.commit()

            return {
                "status": True,
                "error": 0,
                "message": f"Food item {food_id} removed successfully",
                "data": {}
            }, 200

        except Exception as e:
            self.session.rollback()
            return {
                "status": False,
                "error": 1,
                "message": f"Failed to remove food item: {str(e)}",
                "data": {}
            }, 500

        finally:
            self.session.close()
