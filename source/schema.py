from pydantic import BaseModel


class ProductCreate(BaseModel):
    name: str
    description: str
    price: int
    category: str
    stock: int


class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True


class PaginatedProducts(BaseModel):
    page: int
    size: int
    total: int
    total_pages: int
    data: list[ProductResponse]