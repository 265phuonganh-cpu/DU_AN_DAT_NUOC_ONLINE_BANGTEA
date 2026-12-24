from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_user
from app.models import Category, Drink, Order, Promotion, Review, Topping
from app.services.text_utils import normalize_vi
from app.templating import render

router = APIRouter()


def active_promotions(db):
    today = date.today()
    return (
        db.query(Promotion)
        .filter(
            Promotion.is_active.is_(True),
            Promotion.start_date <= today,
            Promotion.end_date >= today,
        )
        .order_by(Promotion.id)
        .all()
    )


@router.get('/')
def home(request: Request, db: Session = Depends(get_db), user=Depends(get_user)):
    """Task 42 + 88: trang chủ."""
    drinks = (
        db.query(Drink)
        .filter(Drink.is_available.is_(True))
        .order_by(Drink.id)
        .limit(6)
        .all()
    )
    categories = db.query(Category).order_by(Category.id).all()
    return render(
        request,
        db,
        user,
        'home.html',
        drinks=drinks,
        categories=categories,
        promos=active_promotions(db),
    )


@router.get('/menu')
def menu_list(
    request: Request,
    q: str = '',
    category_id: str = '',
    db: Session = Depends(get_db),
    user=Depends(get_user),
):
    """Task 42 + 47: menu, tìm kiếm tiếng Việt chuẩn cả SQLite & MySQL."""
    query = db.query(Drink).filter(Drink.is_available.is_(True))
    selected = int(category_id) if category_id.isdigit() else None
    if selected:
        query = query.filter(Drink.category_id == selected)
    drinks = query.order_by(Drink.category_id, Drink.name).all()
    q = q.strip()
    if q:
        q_norm = normalize_vi(q)
        drinks = [d for d in drinks if q_norm in normalize_vi(d.name)]
    categories = db.query(Category).order_by(Category.id).all()
    return render(
        request,
        db,
        user,
        'menu/list.html',
        drinks=drinks,
        categories=categories,
        q=q,
        selected=selected,
    )


@router.get('/menu/{drink_id}')
def drink_detail(
    drink_id: int,
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(get_user),
):
    """Task 42 + 44 + 47 + 48: chi tiết đồ uống, topping đang bán, phụ phí size và đánh giá."""
    drink = db.get(Drink, drink_id)
    if not drink or not drink.is_available:
        raise HTTPException(status_code=404, detail='Không tìm thấy đồ uống này')
    toppings = (
        db.query(Topping)
        .filter(Topping.is_available.is_(True))
        .order_by(Topping.id)
        .all()
    )
    reviews = (
        db.query(Review)
        .filter(Review.drink_id == drink.id)
        .order_by(Review.id.desc())
        .all()
    )
    average = round(sum(r.rating for r in reviews) / len(reviews), 1) if reviews else None
    reviewable_order = None
    if user:
        reviewed = {r.order_id for r in reviews if r.user_id == user.id}
        done = (
            db.query(Order)
            .filter(Order.user_id == user.id, Order.status == 'COMPLETED')
            .order_by(Order.id.desc())
            .all()
        )
        for order in done:
            if order.id not in reviewed and any(i.drink_id == drink.id for i in order.items):
                reviewable_order = order
                break
    return render(
        request,
        db,
        user,
        'menu/detail.html',
        drink=drink,
        toppings=toppings,
        reviews=reviews,
        average=average,
        reviewable_order=reviewable_order,
    )


@router.get('/promotions')
def promotions(request: Request, db: Session = Depends(get_db), user=Depends(get_user)):
    """Task 57 + 58: trang ưu đãi."""
    return render(request, db, user, 'menu/promotions.html', promos=active_promotions(db))