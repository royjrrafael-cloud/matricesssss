import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

import jwt

from app.config import ALGORITMO, SECRET_KEY, TOKEN_MINUTOS

ITERACIONES = 120_000


def hashear_password(password: str) -> str:
    sal = secrets.token_hex(8)
    resumen = hashlib.pbkdf2_hmac("sha256", password.encode(), sal.encode(), ITERACIONES)
    return f"pbkdf2${ITERACIONES}${sal}${resumen.hex()}"


def verificar_password(password: str, guardado: str) -> bool:
    try:
        _, iteraciones, sal, esperado = guardado.split("$")
    except ValueError:
        return False
    resumen = hashlib.pbkdf2_hmac("sha256", password.encode(), sal.encode(), int(iteraciones))
    return hmac.compare_digest(resumen.hex(), esperado)


def crear_token(user_id: int, username: str) -> str:
    expira = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_MINUTOS)
    datos = {"sub": str(user_id), "username": username, "exp": expira}
    return jwt.encode(datos, SECRET_KEY, algorithm=ALGORITMO)


def leer_token(token: str) -> dict:
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITMO])
