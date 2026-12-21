from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app import models  # noqa: F401 (đăng ký 11 bảng ORM)
from app.config import SECRET_KEY
from app.database import Base, SessionLocal, engine
from app.routers import menu
from app.seed import seed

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
app.include_router(menu.router)


@app.get('/health')
def health_check():
    return {'status': 'ok', 'app': 'Băng Tea'}


# Các router còn lại sẽ được gắn dần ở các task/sprint tiếp theo:
# Sprint 1 (Task 40): from app.routers import auth
# Sprint 2: from app.routers import cart
# Sprint 3: from app.routers import orders
# Sprint 4: from app.routers import account, reviews, staff