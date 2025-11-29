from pydantic import BaseModel, Field 
from decimal import Decimal
from datetime import datetime
from ..models.enums import CategoryEnum

from pydantic import BaseModel
from typing import Optional

# Schema for reading (response)
class ProductResponse(BaseModel):
    id: int
    farmer_id: int
    category_id: int
    name: str
    image: str  # store filename or URL
    unit_price: float
    quantity: int

    class Config:
        orm_mode = True  # allows reading from SQLAlchemy models


# Schema for creating a product (request)
class ProductCreate(BaseModel):
    farmer_id: int
    category_id: int
    name: str
    unit_price: float
    quantity: int








# from pydantic import BaseModel, constr, EmailStr, validator, constr
# from datetime import datetime
# from typing import Optional
# from enum import Enum
# from decimal import Decimal




# class CategoryEnum(str, Enum):
#     tubers = "tubers"
#     fruits = "fruits"
#     grains = "grains"
#     vegetables = "vegetables"
#     cereals = "cereals"
#     oils = "oils"
#     livestock = "livestock"
#     latex = "latex"


# class ProductCreate(BaseModel):
#     name: constr(min_length=4, max_length=20)
#     price: Decimal
#     quantity: int
#     category: CategoryEnum



# class ProductResponse(BaseModel):
#     id: int
#     name: constr(min_length=4, max_length=20)
#     price: Decimal
#     quantity: int
#     category: CategoryEnum
#     created_at: Optional[datetime] = None
#     updated_at: Optional[datetime] = None
#     user_id: int


# class ProductUpdate(BaseModel):
#     name: Optional[constr(min_length=4, max_length=20)] = None
#     price: Optional[Decimal] = None
#     quantity: Optional[int] = None
#     category: Optional[CategoryEnum] = None


#     class Config:
#         from_attributes = True
    
#     # class Config:
#     #     orm_mode = True