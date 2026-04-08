from  sqlalchemy import Integer, Text,  ForeignKey, String, Numeric, Column, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime


class Users(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(50))
    password = Column(String(200))
    created_at = Column(DateTime, default=datetime.now())

    orders = relationship('Orders', back_populates='user')


class Category(Base):
    __tablename__ = 'category'

    id = Column(Integer, primary_key=True)
    name = Column(String(50))

    products = relationship('Products', back_populates='category')


class Products(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    title = Column(String(50))
    desc = Column(String(200))
    price = Column(Numeric(10,2))
    category_id = Column(Integer, ForeignKey('category.id'))

    category = relationship('Category', back_populates='products')
    items = relationship('OrderItems', back_populates='product')


class Orders(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key= True)
    user_id = Column(Integer, ForeignKey('users.id'))
    created_at = Column(DateTime, default=datetime.now())

    user = relationship('Users', back_populates='orders')
    items = relationship('OrderItems', back_populates='order')


class OrderItems(Base):
    __tablename__ = 'order_items'

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    count = Column(Integer)

    order = relationship('Orders', back_populates='items')
    product = relationship('Products', back_populates='items')
