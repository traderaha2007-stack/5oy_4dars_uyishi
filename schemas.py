from typing import Annotated
from pydantic import BaseModel, Field


class CategoryCreate(BaseModel):
    name: Annotated[str, Field(max_length=100)]

class CategoryResponse(BaseModel):
    id: int

    class Config:
        from_attributes = True


class NewCreate(BaseModel):
    name: Annotated[str, Field(max_length=100)]
    price: Annotated[int, Field(ge=1, le=100)]
    author: Annotated[str, Field(max_length=100)]
    category_id: int

class NewResponse(BaseModel):
    id: int

    class Config:
        from_attributes = True

