from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import flash, get_user
from app.models import User
from app.security import hash_password, verify_password
from app.services.validators import clean_phone, validate_register
from app.templating import render

router = APIRouter()


def safe_next(value: str) -> str:
    return (
        value
        if value and value.startswith('/')
        and not value.startswith('//')
        else '/'
    )


@router.get('/register')
def register_form(
    request: Request,
    db: Session = Depends(get_db),
    user=Depends(get_user)
):
    if user:
        return RedirectResponse('/', status_code=303)

    return render(
        request, db, user,
        'auth/register.html',
        form={},
        errors=[]
    )


@router.post('/register')
def register(
    request: Request,
    full_name: str = Form(''),
    email: str = Form(''),
    phone: str = Form(''),
    password: str = Form(''),
    db: Session = Depends(get_db),
    user=Depends(get_user)
):
    email = email.strip().lower()

    errors = validate_register(
        full_name, email, phone, password
    )

    if not errors and db.query(User).filter(
        User.email == email
    ).first():
        errors.append('Email này đã được đăng ký')

    form = {
        'full_name': full_name,
        'email': email,
        'phone': phone
    }

    if errors:
        return render(
            request, db, user,
            'auth/register.html',
            status_code=400,
            form=form,
            errors=errors
        )

    db.add(User(
        full_name=full_name.strip(),
        email=email,
        phone=clean_phone(phone) or None,
        password_hash=hash_password(password),
        role='customer'
    ))

    try:
        db.commit()

    except IntegrityError:
        db.rollback()

        return render(
            request, db, user,
            'auth/register.html',
            status_code=400,
            form=form,
            errors=['Email này đã được đăng ký']
        )

    flash(request, 'Đăng ký thành công, hãy đăng nhập')

    return RedirectResponse('/login', status_code=303)

@router.get('/login')
def login_form(
    request: Request,
    next: str = '/',
    db: Session = Depends(get_db),
    user=Depends(get_user)
):
    if user:
        return RedirectResponse('/', status_code=303)

    return render(
        request, db, user,
        'auth/login.html',
        next=safe_next(next),
        errors=[],
        email=''
    )


@router.post('/login')
def login(
    request: Request,
    email: str = Form(''),
    password: str = Form(''),
    next: str = Form('/'),
    db: Session = Depends(get_db),
    user=Depends(get_user)
):
    found = db.query(User).filter(
        User.email == email.strip().lower()
    ).first()

    if not found or not verify_password(
        password, found.password_hash
    ):
        return render(
            request, db, user,
            'auth/login.html',
            status_code=401,
            next=safe_next(next),
            errors=['Sai email hoặc mật khẩu'],
            email=email
        )

    request.session['user_id'] = found.id

    return RedirectResponse(
        safe_next(next),
        status_code=303
    )


@router.post('/logout')
def logout(request: Request):
    request.session.clear()

    return RedirectResponse('/', status_code=303)