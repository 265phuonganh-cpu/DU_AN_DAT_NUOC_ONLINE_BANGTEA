from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title='Băng Tea')
app.mount('/static', StaticFiles(directory=str(BASE_DIR / 'static')), name='static')


@app.get('/health')
def health_check():
    return {'status': 'ok', 'app': 'Băng Tea'}


@app.get('/', response_class=HTMLResponse)
def temp_home():
    return '<h1>Băng Tea – Khung Sprint 0 đã chạy!</h1><p>Xem <a href="/docs">/docs</a> hoặc <a href="/health">/health</a>.</p>'