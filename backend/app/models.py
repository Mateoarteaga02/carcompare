from sqlalchemy import Column, Integer, String, Float, DateTime
from .database import Base


class Ad(Base):
    __tablename__ = 'ads'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    url = Column(String, nullable=False)
    model_name = Column(String, index=True)
    scraped_at = Column(DateTime)


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    api_key = Column(String, unique=True, nullable=False)
