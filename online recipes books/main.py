from fastapi import FastAPI
from routers import recipes, categoris

app= FastAPI()

app.include_router(recipes.router, prefix="/recipes")
app.include_router(categoris.router, prefix="/categoris")

@app.get("/")
def home():
    return {"message":"online Recipes Books"}