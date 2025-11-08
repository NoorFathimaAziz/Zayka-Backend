from src.database import db
from src.models.category import Category

class CategoryGetHandler:
    def __init__(self):
        self.session = db.session()

    def get_all(self):
        try:
            categories = self.session.query(Category).all()
            category_list = [
                {
                    "category_id": category.category_id,
                    "name": category.name
                }
                for category in categories
            ]

            return {
                "status": True,
                "error": 0,
                "message": "Categories fetched successfully",
                "data": category_list
            }

        except Exception as e:
            return {
                "status": False,
                "error": 1,
                "message": f"Failed to fetch categories due to {e}",
                "data": []
            }
