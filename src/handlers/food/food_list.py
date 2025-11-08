# To fetch all the FOOD list to front end


from src.models.food import Food
from src.database import db


class FoodListHandler:
    def __init__(self):
        self.session = db.session()

    # Handler function to fetch all food items from the database    
    def list(self):
        try:
            food_items = self.session.query(Food).all()

            result = []
            for item in food_items:
                result.append({
                "_id": str(item.food_id),  # ✅ matches frontend's `_id`
                "name": item.name,
                "price": item.price,
                "description": item.description,
                "image": item.image,
                "category": item.category.name if item.category else None,
            })
            return result
        except Exception as e:
            raise e
