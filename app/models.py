from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from app.constants import vn_now


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(20), default='customer', nullable=False)
    address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=vn_now, nullable=False)

    cart_items: Mapped[list[CartItem]] = relationship(back_populates='user', cascade='all, delete-orphan')
    orders: Mapped[list[Order]] = relationship(back_populates='user')
    reviews: Mapped[list[Review]] = relationship(back_populates='user')


class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    slug: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    display_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    products: Mapped[list[Product]] = relationship(back_populates='category')


class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_id: Mapped[int] = mapped_column(ForeignKey('categories.id'), nullable=False)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    slug: Mapped[str] = mapped_column(String(160), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    base_price: Mapped[int] = mapped_column(Integer, nullable=False)
    image_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_featured: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=vn_now, nullable=False)

    category: Mapped[Category] = relationship(back_populates='products')
    cart_items: Mapped[list[CartItem]] = relationship(back_populates='product')
    order_items: Mapped[list[OrderItem]] = relationship(back_populates='product')
    reviews: Mapped[list[Review]] = relationship(back_populates='product')


class Topping(Base):
    __tablename__ = 'toppings'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    cart_item_toppings: Mapped[list[CartItemTopping]] = relationship(back_populates='topping')
    order_item_toppings: Mapped[list[OrderItemTopping]] = relationship(back_populates='topping')


class Promotion(Base):
    __tablename__ = 'promotions'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    discount_type: Mapped[str] = mapped_column(String(20), default='FIXED', nullable=False)
    discount_value: Mapped[int] = mapped_column(Integer, nullable=False)
    min_order_amount: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    max_discount: Mapped[int | None] = mapped_column(Integer, nullable=True)
    usage_limit: Mapped[int | None] = mapped_column(Integer, nullable=True)
    used_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    start_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    end_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    orders: Mapped[list[Order]] = relationship(back_populates='promotion')


class CartItem(Base):
    __tablename__ = 'cart_items'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'), nullable=False)
    size: Mapped[str] = mapped_column(String(5), default='M', nullable=False)
    ice_level: Mapped[str] = mapped_column(String(20), default='100%', nullable=False)
    sugar_level: Mapped[str] = mapped_column(String(20), default='100%', nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    note: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=vn_now, nullable=False)

    user: Mapped[User] = relationship(back_populates='cart_items')
    product: Mapped[Product] = relationship(back_populates='cart_items')
    toppings: Mapped[list[CartItemTopping]] = relationship(
        back_populates='cart_item', cascade='all, delete-orphan'
    )


class CartItemTopping(Base):
    __tablename__ = 'cart_item_toppings'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cart_item_id: Mapped[int] = mapped_column(ForeignKey('cart_items.id', ondelete='CASCADE'), nullable=False)
    topping_id: Mapped[int] = mapped_column(ForeignKey('toppings.id'), nullable=False)

    cart_item: Mapped[CartItem] = relationship(back_populates='toppings')
    topping: Mapped[Topping] = relationship(back_populates='cart_item_toppings')


class Order(Base):
    __tablename__ = 'orders'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_code: Mapped[str] = mapped_column(String(30), unique=True, index=True, nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    promotion_id: Mapped[int | None] = mapped_column(ForeignKey('promotions.id'), nullable=True)
    fulfillment_type: Mapped[str] = mapped_column(String(20), default='DELIVERY', nullable=False)
    receiver_name: Mapped[str] = mapped_column(String(100), nullable=False)
    receiver_phone: Mapped[str] = mapped_column(String(20), nullable=False)
    shipping_address: Mapped[str | None] = mapped_column(String(255), nullable=True)
    payment_method: Mapped[str] = mapped_column(String(20), default='COD', nullable=False)
    payment_status: Mapped[str] = mapped_column(String(20), default='UNPAID', nullable=False)
    status: Mapped[str] = mapped_column(String(20), default='PENDING', nullable=False)
    subtotal: Mapped[int] = mapped_column(Integer, nullable=False)
    discount_amount: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    shipping_fee: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_amount: Mapped[int] = mapped_column(Integer, nullable=False)
    customer_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    cancel_reason: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=vn_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=vn_now, onupdate=vn_now, nullable=False)

    user: Mapped[User] = relationship(back_populates='orders')
    promotion: Mapped[Promotion | None] = relationship(back_populates='orders')
    items: Mapped[list[OrderItem]] = relationship(back_populates='order', cascade='all, delete-orphan')
    reviews: Mapped[list[Review]] = relationship(back_populates='order')


class OrderItem(Base):
    __tablename__ = 'order_items'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_id: Mapped[int] = mapped_column(ForeignKey('orders.id', ondelete='CASCADE'), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'), nullable=False)
    product_name: Mapped[str] = mapped_column(String(150), nullable=False)
    size: Mapped[str] = mapped_column(String(5), default='M', nullable=False)
    ice_level: Mapped[str] = mapped_column(String(20), default='100%', nullable=False)
    sugar_level: Mapped[str] = mapped_column(String(20), default='100%', nullable=False)
    unit_price: Mapped[int] = mapped_column(Integer, nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    line_total: Mapped[int] = mapped_column(Integer, nullable=False)
    note: Mapped[str | None] = mapped_column(String(255), nullable=True)

    order: Mapped[Order] = relationship(back_populates='items')
    product: Mapped[Product] = relationship(back_populates='order_items')
    toppings: Mapped[list[OrderItemTopping]] = relationship(
        back_populates='order_item', cascade='all, delete-orphan'
    )


class OrderItemTopping(Base):
    __tablename__ = 'order_item_toppings'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_item_id: Mapped[int] = mapped_column(ForeignKey('order_items.id', ondelete='CASCADE'), nullable=False)
    topping_id: Mapped[int] = mapped_column(ForeignKey('toppings.id'), nullable=False)
    topping_name: Mapped[str] = mapped_column(String(100), nullable=False)
    topping_price: Mapped[int] = mapped_column(Integer, nullable=False)

    order_item: Mapped[OrderItem] = relationship(back_populates='toppings')
    topping: Mapped[Topping] = relationship(back_populates='order_item_toppings')


class Review(Base):
    __tablename__ = 'reviews'
    __table_args__ = (
        UniqueConstraint('user_id', 'order_id', 'product_id', name='uq_review_user_order_product'),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'), nullable=False)
    order_id: Mapped[int] = mapped_column(ForeignKey('orders.id'), nullable=False)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    comment: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=vn_now, nullable=False)

    user: Mapped[User] = relationship(back_populates='reviews')
    product: Mapped[Product] = relationship(back_populates='reviews')
    order: Mapped[Order] = relationship(back_populates='reviews')