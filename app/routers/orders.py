from fastapi import (
    APIRouter,
    Depends,
    Form,
    HTTPException,
    Request,
)
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import flash, login_required
from app.models import Address, Order
from app.services.cart_service import (
    get_cart_items,
    serialize_cart,
)
from app.services.order_service import (
    OrderError,
    create_order,
    preview_discount,
    tracking_info,
)
from app.templating import render

router = APIRouter()


def redirect(url: str):
    return RedirectResponse(url, status_code=303)


def own_order(db, user, order_id):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == user.id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail='Không tìm thấy đơn hàng'
        )

    return order


def checkout_context(db, user, form=None, errors=None):
    cart = serialize_cart(
        get_cart_items(db, user.id)
    )

    if form is None:
        default = next(
            (a for a in user.addresses if a.is_default),
            user.addresses[0] if user.addresses else None
        )

        form = {
            'fulfillment_type': 'DELIVERY',
            'receiver_name': (
                default.receiver_name
                if default else user.full_name
            ),
            'phone': (
                default.phone
                if default else (user.phone or '')
            ),
            'address_line': (
                default.address_line if default else ''
            ),
            'payment_method': 'COD',
            'promotion_code': '',
        }

    return {
        'cart': cart,
        'form': form,
        'errors': errors or []
    }


@router.get('/checkout')
def checkout_page(
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(login_required)
):
    """Task 54: trang checkout."""
    if not get_cart_items(db, user.id):
        flash(
            request,
            'Giỏ hàng đang trống, hãy chọn món trước',
            'warning'
        )
        return redirect('/menu')

    return render(
        request,
        db,
        user,
        'orders/checkout.html',
        **checkout_context(db, user)
    )


@router.post('/checkout')
def checkout_submit(
    request: Request,
    fulfillment_type: str = Form('DELIVERY'),
    receiver_name: str = Form(''),
    phone: str = Form(''),
    address_line: str = Form(''),
    payment_method: str = Form('COD'),
    promotion_code: str = Form(''),
    save_address: str = Form(''),
    db: Session = Depends(get_db),
    user=Depends(login_required)
):
    """Task 50 + 51 + 108: tạo đơn từ giỏ hàng."""
    form = {
        'fulfillment_type': fulfillment_type,
        'receiver_name': receiver_name,
        'phone': phone,
        'address_line': address_line,
        'payment_method': payment_method,
        'promotion_code': promotion_code,
    }

    try:
        order = create_order(
            db,
            user,
            receiver_name,
            phone,
            address_line,
            payment_method,
            promotion_code,
            fulfillment_type=fulfillment_type,
        )
    except OrderError as e:
        return render(
            request,
            db,
            user,
            'orders/checkout.html',
            status_code=400,
            **checkout_context(
                db,
                user,
                form=form,
                errors=e.errors
            )
        )

    if save_address and order.fulfillment_type == 'DELIVERY':
        dup = db.query(Address).filter(
            Address.user_id == user.id,
            Address.receiver_name == order.receiver_name,
            Address.phone == order.phone,
            Address.address_line == order.address_line,
        ).first()

        if not dup:
            db.add(
                Address(
                    user_id=user.id,
                    receiver_name=order.receiver_name,
                    phone=order.phone,
                    address_line=order.address_line,
                    is_default=not user.addresses
                )
            )
            db.commit()

    return redirect(
        f'/orders/{order.id}/confirmation'
    )


class PromoIn(BaseModel):
    code: str


@router.post('/api/promotions/validate')
def promo_validate(
    data: PromoIn,
    db: Session = Depends(get_db),
    user=Depends(login_required),
):
    """Task 52: kiểm tra mã giảm giá trực tiếp ở trang checkout."""
    subtotal = serialize_cart(get_cart_items(db, user.id))['subtotal']
    try:
        discount, _ = preview_discount(db, subtotal, data.code)
    except ValueError as e:
        return JSONResponse({'detail': str(e)}, status_code=400)
    return {'discount': discount, 'total': subtotal - discount}


@router.get('/orders')
def order_history(
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(login_required)
):
    """Task 59 + 111: lịch sử đặt hàng, đơn mới nhất trước."""
    orders = (
        db.query(Order)
        .filter(Order.user_id == user.id)
        .order_by(Order.id.desc())
        .all()
    )
    return render(
        request,
        db,
        user,
        'orders/history.html',
        orders=orders
    )


@router.get('/orders/{order_id}')
def order_detail(
    order_id: int,
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(login_required)
):
    """Task 108 + 113: chi tiết đơn đã đặt."""
    order = own_order(db, user, order_id)
    return render(
        request,
        db,
        user,
        'orders/detail.html',
        order=order,
        tracking=tracking_info(order)
    )


@router.get('/orders/{order_id}/confirmation')
def order_confirmation(
    order_id: int,
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(login_required)
):
    """Task 53 + 110: trang xác nhận đơn vừa đặt."""
    order = own_order(db, user, order_id)
    return render(
        request,
        db,
        user,
        'orders/confirmation.html',
        order=order,
        tracking=tracking_info(order)
    )


@router.post('/orders/{order_id}/pay')
def pay_order(
    order_id: int,
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(login_required)
):
    """Task 162: xác nhận thanh toán mô phỏng (chặn IDOR, COD, đơn đã hủy và bấm lần 2)."""
    order = own_order(db, user, order_id)

    if order.payment_method == 'COD':
        flash(
            request,
            'Đơn hàng thanh toán khi nhận hàng.',
            'warning'
        )
        return redirect(
            f'/orders/{order.id}/confirmation'
        )

    if order.status == 'CANCELLED':
        flash(
            request,
            'Đơn hàng đã bị hủy, không thể thanh toán.',
            'warning'
        )
        return redirect(
            f'/orders/{order.id}/confirmation'
        )

    if order.payment_status == 'PAID':
        flash(
            request,
            'Đơn hàng này đã được thanh toán trước đó.',
            'info'
        )
        return redirect(
            f'/orders/{order.id}/confirmation'
        )

    order.payment_status = 'PAID'
    db.commit()

    flash(
        request,
        'Xác nhận thanh toán thành công.',
        'success'
    )

    return redirect(
        f'/orders/{order.id}/confirmation'
    )


@router.get('/api/orders/{order_id}/tracking')
def order_tracking(
    order_id: int,
    db: Session = Depends(get_db),
    user=Depends(login_required)
):
    """Task 110: API theo dõi trạng thái đơn hàng."""
    order = own_order(db, user, order_id)
    return tracking_info(order)