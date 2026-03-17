from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[int] = mapped_column(primary_key=True, unique=True)
    name: Mapped[str] = mapped_column(String(50))

    news: Mapped[list['New']] = relationship('New', back_populates='categories')


class New(Base):
    __tablename__ = 'news'

    id: Mapped[int] = mapped_column(primary_key=True, unique=True)
    name: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column()
    author: Mapped[str] = mapped_column(String(50))

    categories_id: Mapped[int] = mapped_column(ForeignKey('categories.id'))

    categories: Mapped['Category'] = relationship('Category', back_populates='news')
