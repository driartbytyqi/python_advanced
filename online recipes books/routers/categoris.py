
from fastapi import APIRouter, HTTPException
from models.category import Category, CategoryCreate, CategoryResponse

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

# Temporary storage
categories = []
next_id = 1


@router.post("/", response_model=CategoryResponse)
def create_category(category: CategoryCreate):
    global next_id

    new_category = {
        "id": next_id,
        "name": category.name
    }

    categories.append(new_category)
    next_id += 1

    return new_category


@router.get("/", response_model=list[CategoryResponse])
def get_categories():
    return categories


@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int):
    for category in categories:
        if category["id"] == category_id:
            return category

    raise HTTPException(
        status_code=404,
        detail="Category not found"
    )


@router.delete("/{category_id}")
def delete_category(category_id: int):
    for category in categories:
        if category["id"] == category_id:
            categories.remove(category)
            return {"message": "Category deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Category not found"
    )
