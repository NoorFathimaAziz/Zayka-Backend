from src.database import db
from src.models.category import Category

class CategoryAddHandler:
    def __init__(self):
        self.session = db.session()

    def create(self, request):
        try:
            body = request.json
            name = body.get("name")

            if not name:
                return {
                    "status": False,
                    "error": 1,
                    "message": "Category name is required",
                    "data": {}
                }

            # Check if category already exists
            existing = self.session.query(Category).filter_by(name=name).first()
            if existing:
                return {
                    "status": False,
                    "error": 1,
                    "message": "Category already exists",
                    "data": {}
                }

            new_category = Category(name=name)

            self.session.add(new_category)
            self.session.commit()

            return {
                "status": True,
                "error": 0,
                "message": "Category added successfully",
                "data": {
                    "category_id": new_category.category_id,
                    "name": new_category.name
                }
            }

        except Exception as e:
            self.session.rollback()
            return {
                "status": False,
                "error": 1,
                "message": f"Failed to add category due to {e}",
                "data": {}
            }
