from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import flash, login_required
from app.models import Address
from app.services.validators import PHONE_RE, clean_phone, validate_checkout
from app.templating import render

router = APIRouter()


def redirect(url: str):
    return RedirectResponse(url, status_code=303)


def own_address(db, user, address_id):
    address = db.query(Address).filter(Address.id == address_id, Address.user_id == user.id).first()
    if not address:
        raise HTTPException(status_code=404, detail='Không tìm thấy địa chỉ')
    return address


@router.get('/account')
def account_page(request: Request, db: Session = Depends(get_db), user=Depends(login_required)):
    """Task 56 + 114: thông tin tài khoản và sổ địa chỉ."""
    return render(request, db, user, 'account/account.html', addresses=user.addresses)


@router.post('/account')
def account_update(request: Request, full_name: str = Form(''), phone: str = Form(''),
                   db: Session = Depends(get_db), user=Depends(login_required)):
    phone_clean = clean_phone(phone)
    if len(full_name.strip()) < 2 or (phone_clean and not PHONE_RE.match(phone_clean)):
        flash(request, 'Họ tên hoặc số điện thoại chưa hợp lệ', 'danger')
        return redirect('/account')
    user.full_name = full_name.strip()
    user.phone = phone_clean or None
    db.commit()
    flash(request, 'Đã cập nhật thông tin tài khoản')
    return redirect('/account')


@router.post('/account/addresses')
def address_add(request: Request, receiver_name: str = Form(''), phone: str = Form(''),
                address_line: str = Form(''), is_default: str = Form(''),
                db: Session = Depends(get_db), user=Depends(login_required)):
    errors = validate_checkout(receiver_name, phone, address_line, 'COD', 'DELIVERY')
    if errors:
        flash(request, '; '.join(errors), 'danger')
        return redirect('/account')
    make_default = bool(is_default) or not user.addresses
    if make_default:
        db.query(Address).filter(Address.user_id == user.id).update({'is_default': False})
    db.add(Address(user_id=user.id, receiver_name=receiver_name.strip(), phone=clean_phone(phone),
                   address_line=address_line.strip(), is_default=make_default))
    db.commit()
    flash(request, 'Đã lưu địa chỉ giao hàng')
    return redirect('/account')


@router.post('/account/addresses/{address_id}/default')
def address_default(address_id: int, request: Request, db: Session = Depends(get_db), user=Depends(login_required)):
    address = own_address(db, user, address_id)
    db.query(Address).filter(Address.user_id == user.id).update({'is_default': False})
    address.is_default = True
    db.commit()
    flash(request, 'Đã đặt làm địa chỉ mặc định')
    return redirect('/account')


@router.post('/account/addresses/{address_id}/delete')
def address_delete(address_id: int, request: Request, db: Session = Depends(get_db), user=Depends(login_required)):
    address = own_address(db, user, address_id)
    was_default = address.is_default
    db.delete(address)
    db.commit()
    if was_default:
        db.expire(user, ['addresses'])
        if user.addresses:
            user.addresses[0].is_default = True
            db.commit()
    flash(request, 'Đã xóa địa chỉ')
    return redirect('/account')