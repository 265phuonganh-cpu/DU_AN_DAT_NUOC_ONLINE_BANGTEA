
from fastapi import (
    APIRouter,
    Depends,
    Form,
    HTTPException,
    Request,
)

from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.constants import (
    ALLOWED_TRANSITIONS,
    STATUS_LABELS,
    PAYMENT_LABELS,
    FULFILLMENT_LABELS,
)

from app.database import get_db
from app.deps import flash, staff_required
from app.models import Order
from app.templating import render


router = APIRouter()


@router.get('/staff/orders')
def staff_orders(
    request: Request,
    status: str = '',
    db: Session = Depends(get_db),
    staff=Depends(staff_required),
):
    """Danh sách đơn hàng dành cho nhân viên."""

    query = db.query(Order).order_by(Order.id.desc())

    if status:
        if status not in STATUS_LABELS:
            raise HTTPException(
                status_code=400,
                detail='Trạng thái không hợp lệ'
            )

        query = query.filter(Order.status == status)

    orders = query.all()

    return render(
        request,
        db,
        staff,
        'staff/orders.html',
        orders=orders,
        current=status,
        transitions=ALLOWED_TRANSITIONS,
        STATUS_LABELS=STATUS_LABELS,
        PAYMENT_LABELS=PAYMENT_LABELS,
        FULFILLMENT_LABELS=FULFILLMENT_LABELS,
    )


@router.post('/staff/orders/{order_id}/status')
def staff_update_status(
    order_id: int,
    request: Request,
    status: str = Form(...),
    back_status: str = Form(''),
    db: Session = Depends(get_db),
    staff=Depends(staff_required),
):
    """Cập nhật trạng thái đơn hàng."""

    order = db.get(Order, order_id)

    if not order:
        raise HTTPException(
            status_code=404,
            detail='Không tìm thấy đơn hàng'
        )

    allowed = ALLOWED_TRANSITIONS.get(
        order.status,
        []
    )

    if status not in allowed:

        flash(
            request,
            'Không thể chuyển trạng thái đơn hàng không hợp lệ.',
            'danger'
        )

    else:
        old_payment_status = order.payment_status

        order.status = status

        if (
            status == 'COMPLETED'
            and order.payment_method == 'COD'
        ):
            order.payment_status = 'PAID'

        db.commit()

        if (
            status == 'CANCELLED'
            and old_payment_status == 'PAID'
            and order.payment_method != 'COD'
        ):
            flash(
                request,
                (
                    f'Đơn #{order.id} đã hủy. '
                    'Cần hoàn tiền thủ công cho khách hàng.'
                ),
                'warning'
            )
        else:
            flash(
                request,
                'Cập nhật trạng thái đơn hàng thành công.',
                'success'
            )

    if back_status in STATUS_LABELS:
        target = f'/staff/orders?status={back_status}'
    else:
        target = '/staff/orders'

    return RedirectResponse(
        target,
        status_code=303
    )
