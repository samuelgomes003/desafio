from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Client(Base):
    __tablename__ = 'clients'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    cpf = Column(String(11), nullable=False)
    email = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    favorites = relationship('Favorite', back_populates='client', cascade='all, delete-orphan')

class Favorite(Base):
    __tablename__ = 'favorites'
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey('clients.id'))
    isbn = Column(String, nullable=False)
    title = Column(String)
    authors = Column(String)
    published_year = Column(String)

    __table_args__ = (UniqueConstraint('client_id', 'isbn', name='uq_client_isbn'),)

    client = relationship('Client', back_populates='favorites')
