from pydantic import BaseModel
import uuid
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.db import Base

class Message(BaseModel):
    id: uuid.UUID
    content: str

class Author(Base):
    __tablename__ = "authors"
    author_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    books = relationship("Book", back_populates="author")

class Book(Base):
    __tablename__ = "books"
    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author_id = Column(Integer, ForeignKey("authors.author_id"))
    author = relationship("Author", back_populates="books")

class Reader(Base):
    __tablename__ = "readers"
    reader_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)