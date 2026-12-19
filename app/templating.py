from pathlib import Path

from fastapi.templating import Jinja2Templates
from sqlalchemy import func

from app.constants import (
    FULFILLMENT_LABELS,
    PAYMENT_LABELS,
    SIZE_SURCHARGE,
    STATUS_LABELS,
    STATUS_STEPS,
)
from app.models import CartItem

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / 'templates'))


def money(value):
    return f'{int(value or 0):,}'.replace(',', '.') + 'đ'


def dt(value):
    return value.strftime('%H:%M %d/%m/%Y') if value else ''


templates.env.filters['money'] = money
templates.env.filters['dt'] = dt
templates.env.globals.update(
    STATUS_LABELS=STATUS_LABELS,
    STATUS_STEPS=STATUS_STEPS,
    PAYMENT_LABELS=PAYMENT_LABELS,
    FULFILLMENT_LABELS=FULFILLMENT_LABELS,
    SIZE_SURCHARGE=SIZE_SURCHARGE,
)


def render(request, db, user, name, status_code=200, **context):
    cart_count = 0
    if user:
        cart_count = (db.query(func.coalesce(func.sum(CartItem.quantity), 0))
                      .filter(CartItem.user_id == user.id).scalar())
    context.update(user=user, cart_count=cart_count, flashes=request.session.pop('_flash', []))
    return templates.TemplateResponse(request, name, context, status_code=status_code)