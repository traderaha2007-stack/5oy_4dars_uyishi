from fastapi import FastAPI, Depends, HTTPException
import uvicorn
from sqlalchemy.orm import Session

from database import get_db, engine
from models import Category, New, Base
from schemas import (CategoryCreate, CategoryResponse,
                     NewCreate, NewResponse)

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app. post('/categories/', response_model=CategoryResponse)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    new_category = Category(**category.model_dump())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category


@app.get('/categories/', response_model=list[CategoryResponse])
def get_categorys(db: Session = Depends(get_db)):
    return db.query(Category).all()


@app.get('/categories/{category_id}', response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    categories = db.query(Category).filter(Category.id == category_id)
    if not categories:
        raise HTTPException(status_code=404, detail='Category not found')
    return categories


@app.put('/categories/{category_id}', response_model=CategoryResponse)
def update_category(category_id: int, categories: CategoryCreate, db: Session = Depends(get_db)):
    db_category = db.query(Category).filter(Category.id == category_id).first()
    if not db_category:
        raise HTTPException(status_code=404, detail='Category not found')

    for k, v in categories.model_dump().items():
        setattr(db_category, k, v)

    db.commit()
    db.refresh(db_category)
    return db_category


@app.delete('/categories/{category_id')
def delete_category(category_id: int, db: Session = Depends(get_db)):
    categories = db.query(Category).filter(Category.id == category_id).first()
    if not categories:
        raise HTTPException(status_code=404, detail='Category not found')
    db.delete(categories)
    db.commit()
    return {'message': 'Category deleted'}




@app. post('/news/', response_model=NewResponse)
def create_new(new: NewCreate, db: Session = Depends(get_db)):
    new_news = New(**new.model_dump())
    db.add(new_news)
    db.commit()
    db.refresh(new_news)
    return new_news


@app.get('/news', response_model=list[NewResponse])
def get_new(db: Session = Depends(get_db)):
    return db.query(New).all()


@app.get('/news/{new_id}', response_model=NewResponse)
def get_new(new_id: int, db: Session = Depends(get_db)):
    new = db.query(New).filter(New.id == new_id)
    if not new:
        raise HTTPException(status_code=404, detail='News not found')
    return new


@app.put('/news/{new_id}', response_model=NewResponse)
def update_new(new_id: int, new: NewCreate, db: Session = Depends(get_db)):
    db_new = db.query(New).filter(New.id == new_id).first()
    if not db_new:
        raise HTTPException(status_code=404, detail='News not found')

    for k, v in new.model_dump().items():
        setattr(db_new, k, v)

    db.commit()
    db.refresh(db_new)
    return db_new


@app.delete('/news/{new_id')
def delete_new(new_id: int, db: Session = Depends(get_db)):
    new = db.query(New).filter(New.id == new_id).first()
    if not new:
        raise HTTPException(status_code=404, detail='News not found')
    db.delete(new)
    db.commit()
    return {'message': 'News deleted'}

if __name__ == '__main__':
    uvicorn.run(app, port=8001)