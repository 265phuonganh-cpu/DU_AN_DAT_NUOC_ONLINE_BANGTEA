from contextlib import asynccontextmanager
from urllib.parse import quote

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import func

from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.middleware.sessions import SessionMiddleware

from app import models  # noqa: F401 (đăng ký 11 bảng ORM)
from app.config import SECRET_KEY
from app.database import Base, SessionLocal, engine
from app.deps import NeedLogin
from app.models import CartItem, User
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


@app.get('/health')
def health_check():
    return {'status': 'ok', 'app': 'Băng Tea'}


# Mỗi Sprint tiếp theo sẽ thêm router tương ứng:
# Sprint 1: from app.routers import auth, menu
# Sprint 2: from app.routers import cart
# Sprint 3: from app.routers import orders
# Sprint 4: from app.routers import account, reviews, staff


@app.get('/', response_class=HTMLResponse)
def temp_home():
    return '<h1>Băng Tea – Khung Sprint 0 đã chạy!</h1><p>Xem <a href="/docs">/docs</a> hoặc <a href="/health">/health</a>.</p>'


# CNPMNHOM10-46: Xử lý khi người dùng chưa đăng nhập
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

    # Giữ trạng thái đăng nhập và số lượng giỏ hàng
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