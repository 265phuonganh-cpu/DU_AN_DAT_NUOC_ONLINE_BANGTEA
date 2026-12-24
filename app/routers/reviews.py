from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import flash, login_required
from app.models import Order, Review

router = APIRouter()


@router.post('/reviews')
def create_review(
    request: Request,
    order_id: int = Form(...),
    drink_id: int = Form(...),
    rating: int = Form(...),
    comment: str = Form(''),
    db: Session = Depends(get_db),
    user=Depends(login_required),
):
    """Task 57: đánh giá đồ uống (bảo vệ cả ở tầng code và UNIQUE constraint ở DB)."""
    back = RedirectResponse(f'/menu/{drink_id}#danh-gia', status_code=303)
    order = (
        db.query(Order)
        .filter(Order.id == order_id, Order.user_id == user.id)
        .first()
    )
    if (
        not order
        or order.status != 'COMPLETED'
        or not any(i.drink_id == drink_id for i in order.items)
    ):
        flash(
            request,
            'Bạn chỉ có thể đánh giá món trong đơn đã hoàn thành của mình',
            'danger',
        )
        return back

    if not 1 <= rating <= 5:
        flash(request, 'Số sao phải từ 1 đến 5', 'danger')
        return back

    exists = (
        db.query(Review)
        .filter(
            Review.user_id == user.id,
            Review.order_id == order_id,
            Review.drink_id == drink_id,
        )
        .first()
    )
    if exists:
        flash(request, 'Bạn đã đánh giá món này trong đơn này rồi', 'warning')
        return back

    db.add(
        Review(
            user_id=user.id,
            drink_id=drink_id,
            order_id=order_id,
            rating=rating,
            comment=comment.strip()[:500] or None,
        )
    )
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        flash(request, 'Bạn đã đánh giá món này trong đơn này rồi', 'warning')
        return back

    flash(request, 'Cảm ơn bạn đã đánh giá!')
    return back