from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User


class NeedLogin(Exception):
    """Ném ra khi trang yêu cầu đăng nhập; main.py sẽ chuyển hướng sang /login."""


def get_user(request: Request, db: Session = Depends(get_db)):
    uid = request.session.get('user_id')
    return db.get(User, uid) if uid else None


def login_required(user=Depends(get_user)):
    if not user:
        raise NeedLogin()
    return user


def staff_required(user=Depends(login_required)):
    if user.role != 'staff':
        raise HTTPException(status_code=403, detail='Chỉ nhân viên được phép truy cập')
    return user


def flash(request: Request, message: str, kind: str = 'success'):
    flashes = request.session.get('_flash', [])
    flashes.append([kind, message])
    request.session['_flash'] = flashes