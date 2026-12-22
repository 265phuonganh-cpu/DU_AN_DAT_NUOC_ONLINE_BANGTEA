from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import JSONResponse, RedirectResponse
from sqlalchemy.orm import Session

from app.constants import SIZE_SURCHARGE
from app.database import get_db
from app.deps import flash, login_required
from app.models import CartItem, Drink, Topping
from app.services.cart_service import get_cart_items, serialize_cart, validate_cart
from app.templating import render

router = APIRouter()


def redirect(url: str):
    return RedirectResponse(url, status_code=303)


def own_item(db, user, item_id):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Không tìm thấy món trong giỏ hàng')
    return item


def parse_qty(raw: str):
    try:
        return int((raw or '').strip())
    except ValueError:
        return None


@router.get('/cart')
def cart_page(request: Request, db: Session = Depends(get_db), user=Depends(login_required)):
    """Task 49: xem giỏ hàng."""
    cart = serialize_cart(get_cart_items(db, user.id))
    return render(request, db, user, 'cart/cart.html', cart=cart)


@router.post('/cart/add')
def cart_add(request: Request, drink_id: int = Form(...), size: str = Form('S'), quantity: str = Form('1'),
             topping_ids: list[int] = Form([]), note: str = Form(''),
             db: Session = Depends(get_db), user=Depends(login_required)):
    """Task 95: thêm đồ uống vào giỏ (món giống hệt được cộng dồn, cảnh báo nếu vượt 20 ly)."""
    drink = db.get(Drink, drink_id)
    if not drink or not drink.is_available:
        flash(request, 'Đồ uống không tồn tại hoặc đã hết', 'danger')
        return redirect('/menu')
    size = size.strip().upper()
    qty = parse_qty(quantity)
    if size not in SIZE_SURCHARGE or qty is None or not 1 <= qty <= 20:
        flash(request, 'Size hoặc số lượng không hợp lệ (1–20 ly mỗi món)', 'danger')
        return redirect(f'/menu/{drink_id}')
    toppings = []
    if topping_ids:
        toppings = db.query(Topping).filter(Topping.id.in_(topping_ids), Topping.is_available.is_(True)).all()
    note = note.strip()[:255]
    wanted = {t.id for t in toppings}
    existing = None
    for it in get_cart_items(db, user.id):
        if (it.drink_id == drink.id and it.size == size and (it.note or '') == note
                and {t.id for t in it.toppings} == wanted):
            existing = it
            break
    if existing:
        combined = existing.quantity + qty
        if combined > 20:
            existing.quantity = 20
            flash(request, f'Mỗi món tối đa 20 ly – đã cập nhật {drink.name} lên 20 ly', 'warning')
        else:
            existing.quantity = combined
            flash(request, f'Đã cộng dồn {drink.name} trong giỏ hàng (hiện {combined} ly)')
    else:
        db.add(CartItem(user_id=user.id, drink_id=drink.id, size=size, quantity=qty,
                        note=note or None, toppings=toppings))
        flash(request, f'Đã thêm {drink.name} vào giỏ hàng')
    db.commit()
    return redirect('/cart')


@router.post('/cart/{item_id}/update')
def cart_update(item_id: int, request: Request, quantity: str = Form(''),
                db: Session = Depends(get_db), user=Depends(login_required)):
    """Task 101: sửa số lượng (bắt lỗi nhập chữ/rỗng thân thiện thay vì 422)."""
    item = own_item(db, user, item_id)
    qty = parse_qty(quantity)
    if qty is None or not 1 <= qty <= 20:
        flash(request, 'Số lượng phải là số nguyên từ 1 đến 20. Muốn bỏ món thì bấm Xóa', 'danger')
    else:
        item.quantity = qty
        db.commit()
    return redirect('/cart')


@router.post('/cart/{item_id}/delete')
def cart_delete(item_id: int, request: Request, db: Session = Depends(get_db), user=Depends(login_required)):
    """Task 101: xóa món khỏi giỏ."""
    item = own_item(db, user, item_id)
    db.delete(item)
    db.commit()
    flash(request, 'Đã xóa món khỏi giỏ hàng')
    return redirect('/cart')


@router.get('/api/cart/validate')
def cart_validate(db: Session = Depends(get_db), user=Depends(login_required)):
    """Task 45: API kiểm tra giỏ hàng."""
    errors = validate_cart(get_cart_items(db, user.id))
    return JSONResponse({'valid': not errors, 'errors': errors})
