from contextlib import asynccontextmanager
from urllib.parse import quote

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import func
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.middleware.sessions import SessionMiddleware

from app import models  # noqa: F401
from app.config import SECRET_KEY
from app.database import Base, SessionLocal, engine
from app.deps import NeedLogin
from app.models import CartItem, User
from app.routers import account, auth, cart, menu, orders, reviews, staff
from app.seed import seed
from app.templating import BASE_DIR, templates


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        seed(db)
    yield


app = FastAPI(title='Băng Tea', lifespan=lifespan)

app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
    same_site='lax',
    max_age=60 * 60 * 8
)

app.mount(
    '/static',
    StaticFiles(directory=str(BASE_DIR / 'static')),
    name='static'
)

app.include_router(auth.router)
app.include_router(menu.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(account.router)
app.include_router(reviews.router)
app.include_router(staff.router)


@app.get('/health')
def health_check():
    return {'status': 'ok', 'app': 'Băng Tea'}


# Các router còn lại được tích hợp ở task tiếp theo:
# Sprint 2: cart
# Sprint 3: orders
# Sprint 4: account, reviews, staff


# CNPMNHOM10-46: Xử lý khi chưa đăng nhập
@app.exception_handler(NeedLogin)
async def need_login_handler(request: Request, exc: NeedLogin):

    if request.url.path.startswith('/api/'):
        return JSONResponse(
            {'detail': 'Bạn cần đăng nhập'},
            status_code=401
        )

    if request.method == 'GET':
        target = request.url.path

        if request.url.query:
            target = f'{target}?{request.url.query}'
    else:
        target = '/menu'

    return RedirectResponse(
        f'/login?next={quote(target, safe="")}',
        status_code=303
    )


# CNPMNHOM10-46: Xử lý lỗi toàn cục
@app.exception_handler(StarletteHTTPException)
async def http_error_handler(
    request: Request,
    exc: StarletteHTTPException
):

    if request.url.path.startswith('/api/'):
        return JSONResponse(
            {'detail': exc.detail},
            status_code=exc.status_code
        )

    user, cart_count = None, 0

    uid = (
        request.session.get('user_id')
        if 'session' in request.scope
        else None
    )

    if uid:
        with SessionLocal() as db:
            user = db.get(User, uid)

            if user:
                cart_count = (
                    db.query(
                        func.coalesce(
                            func.sum(CartItem.quantity), 0
                        )
                    )
                    .filter(CartItem.user_id == user.id)
                    .scalar()
                )

    context = {
        'code': exc.status_code,
        'message': exc.detail,
        'user': user,
        'cart_count': cart_count,
        'flashes': [],
    }

    return templates.TemplateResponse(
        request,
        'error.html',
        context,
        status_code=exc.status_code
    )