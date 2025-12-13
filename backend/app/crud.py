from sqlalchemy.orm import Session
from . import models, schemas


def create_ad(db: Session, ad: schemas.AdCreate):
    db_ad = models.Ad(
        title=ad.title,
        price=ad.price,
        url=ad.url,
        model_name=ad.model_name,
        scraped_at=ad.scraped_at,
    )
    db.add(db_ad)
    db.commit()
    db.refresh(db_ad)
    return db_ad


def get_best_ad_by_model(db: Session, model_name: str):
    return db.query(models.Ad).filter(models.Ad.model_name == model_name).order_by(models.Ad.price.asc()).first()


def create_user(db: Session, username: str, api_key: str):
    db_user = models.User(username=username, api_key=api_key)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user_by_api_key(db: Session, key: str):
    return db.query(models.User).filter(models.User.api_key == key).first()
