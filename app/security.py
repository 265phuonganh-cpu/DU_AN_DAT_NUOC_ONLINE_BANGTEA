import bcrypt


def hash_password(password: str) -> str:
    encoded = password.encode('utf-8')
    if len(encoded) > 72:
        raise ValueError('Mật khẩu vượt quá giới hạn 72 byte của bcrypt')
    return bcrypt.hashpw(encoded, bcrypt.gensalt()).decode('utf-8')


def verify_password(password: str, hashed: str) -> bool:
    try:
        encoded = password.encode('utf-8')
        if len(encoded) > 72:
            return False
        return bcrypt.checkpw(encoded, hashed.encode('utf-8'))
    except ValueError:
        return False