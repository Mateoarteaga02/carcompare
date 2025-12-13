from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class AdBase(BaseModel):
    title: str
    price: float
    url: str
    model_name: str
    scraped_at: Optional[datetime]


class AdCreate(AdBase):
    pass


class AdOut(AdBase):
    id: int

    class Config:
        orm_mode = True


class SearchResult(BaseModel):
    best: AdOut
    items: List[AdOut]


class UserCreate(BaseModel):
    username: str


class UserOut(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True


class UserWithKey(BaseModel):
    id: int
    username: str
    api_key: str

    class Config:
        orm_mode = True
