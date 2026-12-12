from models.category import Category

categories = []

def create_category(category: Category):
    categories.append(category)
    return category

def get_categories():
    return categories