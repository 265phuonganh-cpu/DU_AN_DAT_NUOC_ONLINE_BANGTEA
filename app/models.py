from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Table,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, relationship

from app.constants import vn_now

try:
    from app.database import Base
except ImportError:
    class Base(DeclarativeBase):
        pass


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(120), nullable=False, unique=True)
    phone = Column(String(15))
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default='customer')  # customer | staff
    created_at = Column(DateTime, nullable=False, default=vn_now)

    addresses = relationship('Address', cascade='all, delete-orphan', order_by='Address.id')


class Address(Base):
    __tablename__ = 'addresses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    receiver_name = Column(String(100), nullable=False)
    phone = Column(String(15), nullable=False)
    address_line = Column(String(255), nullable=False)
    is_default = Column(Boolean, nullable=False, default=False)


class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(80), nullable=False)


class Drink(Base):
    __tablename__ = 'drinks'

    id = Column(Integer, primary_key=True, autoincrement=True)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    name = Column(String(120), nullable=False)
    description = Column(Text)
    image_url = Column(String(255))
    base_price = Column(Integer, nullable=False)  # giá size S
    is_available = Column(Boolean, nullable=False, default=True)

    category = relationship('Category')


class Topping(Base):
    __tablename__ = 'toppings'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(80), nullable=False)
    price = Column(Integer, nullable=False)
    is_available = Column(Boolean, nullable=False, default=True)


cart_item_toppings = Table(
    'cart_item_toppings',
    Base.metadata,
    Column('cart_item_id', Integer, ForeignKey('cart_items.id', ondelete='CASCADE'), primary_key=True),
    Column('topping_id', Integer, ForeignKey('toppings.id'), primary_key=True),
)


class CartItem(Base):
    __tablename__ = 'cart_items'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    drink_id = Column(Integer, ForeignKey('drinks.id'), nullable=False)
    size = Column(String(1), nullable=False, default='S')
    quantity = Column(Integer, nullable=False, default=1)
    note = Column(String(255))

    drink = relationship('Drink')
    toppings = relationship('Topping', secondary=cart_item_toppings, order_by='Topping.id')


class Promotion(Base):
    __tablename__ = 'promotions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(30), nullable=False, unique=True)
    discount_percent = Column(Integer, nullable=False)
    max_discount = Column(Integer, nullable=False)
    min_order = Column(Integer, nullable=False, default=0)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)


class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    fulfillment_type = Column(String(10), nullable=False, default='DELIVERY')  # DELIVERY | PICKUP
    receiver_name = Column(String(100), nullable=False)
    phone = Column(String(15), nullable=False)
    address_line = Column(String(255), nullable=False)
    subtotal = Column(Integer, nullable=False)
    discount = Column(Integer, nullable=False, default=0)
    total = Column(Integer, nullable=False)
    promotion_id = Column(Integer, ForeignKey('promotions.id'), nullable=True)
    payment_method = Column(String(10), nullable=False, default='COD')  # COD | BANK | EWALLET
    payment_status = Column(String(10), nullable=False, default='UNPAID')  # UNPAID | PAID
    status = Column(String(15), nullable=False, default='PENDING')
    created_at = Column(DateTime, nullable=False, default=vn_now)

    items = relationship('OrderItem', cascade='all, delete-orphan', order_by='OrderItem.id')
    promotion = relationship('Promotion')


class OrderItem(Base):
    __tablename__ = 'order_items'

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey('orders.id', ondelete='CASCADE'), nullable=False)
    drink_id = Column(Integer, ForeignKey('drinks.id'), nullable=False)
    drink_name = Column(String(120), nullable=False)
    size = Column(String(1), nullable=False)
    quantity = Column(Integer, nullable=False)
    toppings_text = Column(String(255))
    note = Column(String(255))
    unit_price = Column(Integer, nullable=False)


class Review(Base):
    __tablename__ = 'reviews'
    __table_args__ = (
        UniqueConstraint('user_id', 'order_id', 'drink_id', name='uq_review_user_order_drink'),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    drink_id = Column(Integer, ForeignKey('drinks.id'), nullable=False)
    order_id = Column(Integer, ForeignKey('orders.id'), nullable=False)
    rating = Column(Integer, nullable=False)
    comment = Column(String(500))
    created_at = Column(DateTime, nullable=False, default=vn_now)

    user = relationship('User')