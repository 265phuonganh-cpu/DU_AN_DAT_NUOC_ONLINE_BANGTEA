from pydantic import BaseModel, Field
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

class MonHang(BaseModel):
    drink_id: int
    so_luong: int = Field(gt=0)

router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("/", response_class=HTMLResponse)
def xem_gio_hang():
    return HTMLResponse("""
    <!DOCTYPE html>
    <html lang="vi">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Giỏ hàng | Băng Tea</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f6f8fa;
                color: #263238;
                margin: 0;
                padding: 24px;
            }
            main {
                max-width: 900px;
                margin: auto;
                background: white;
                padding: 24px;
                border-radius: 12px;
            }
            h1 { color: #168b80; }
            .empty {
                text-align: center;
                padding: 32px 0;
            }
            a {
                display: inline-block;
                background: #168b80;
                color: white;
                padding: 12px 20px;
                border-radius: 8px;
                text-decoration: none;
            }
        </style>
    </head>
    <body>
        <main>
            <h1>Giỏ hàng</h1>
            <div class="empty">
                <p>Giỏ hàng của bạn đang trống.</p>
                <a href="/menu">Mua thêm</a>
            </div>
        </main>
    </body>
    </html>
    """)


@router.get("/")
def xem_gio_hang():
    return {"items": gio_hang}


@router.post("/")
def them_mon(mon: MonHang):
    gio_hang.append(mon.model_dump())
    return {"message": "Đã thêm món", "items": gio_hang}