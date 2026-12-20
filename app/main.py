from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app import models  # noqa: F401 (đăng ký 11 bảng ORM)
from app.config import SECRET_KEY
from app.database import Base, SessionLocal, engine
from app.seed import seed
from app.routers import auth

BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        seed(db)
    yield


app = FastAPI(title='Băng Tea', lifespan=lifespan)
app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY, same_site='lax', max_age=60 * 60 * 8)
app.mount('/static', StaticFiles(directory=str(BASE_DIR / 'static')), name='static')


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
app.include_router(auth.router)