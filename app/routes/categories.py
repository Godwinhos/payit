from fastapi import APIRouter, HTTPException, status, Depends, Form
from sqlalchemy.orm import Session
from ..models.product_category import ProductCategory
from app.database import get_db

router = APIRouter(prefix="/category", tags=["Category"])


@router.post("/create", status_code=201)
def create_category(
    category_name: str = Form(...),
    db: Session = Depends(get_db)
):

    # Check if exists
    exists = db.query(ProductCategory).filter(ProductCategory.category_name == category_name).first()

    if exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Category '{category_name}' already exists"
        )

    # Save new category
    new_category = ProductCategory(category_name=category_name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return {
        "message": "Category created successfully",
        "data": {
            "id": new_category.id,
            "category_name": new_category.category_name
        }
    }


@router.get("/all")
def get_all_categories(db: Session = Depends(get_db)):
    categories = db.query(ProductCategory).all()

    return {
        "count": len(categories),
        "data": [
            {"id": c.id, "category_name": c.category_name}
            for c in categories
        ]
    }
