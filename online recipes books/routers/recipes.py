from models.recipe import Recipe, RecipeCreate

recipes = []

def create_recipe(recipe : RecipeCreate):
    new_recipe = Recipe(
        id=len(recipes)+1,
        **recipe.model_dump()
    )
    recipes.append(new_recipe)
    return new_recipe

def get_recipes():
    return recipes