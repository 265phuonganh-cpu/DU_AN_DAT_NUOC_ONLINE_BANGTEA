import unicodedata


def normalize_vi(text: str) -> str:
    """Chuyển tiếng Việt về chữ thường không dấu để tìm kiếm chính xác trên cả SQLite và MySQL."""
    s = (text or '').strip().lower().replace('đ', 'd')
    nfkd = unicodedata.normalize('NFKD', s)
    return ''.join(ch for ch in nfkd if not unicodedata.combining(ch))