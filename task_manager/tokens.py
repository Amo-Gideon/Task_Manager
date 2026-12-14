import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta, timezone
from task_manager.config import SECRET_KEY

def create_access_token(user_id: int) -> str:
    if not SECRET_KEY:
        raise RuntimeError("SECRET_KEY is not configured")

    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=30)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": expire
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )

    return token


def verify_access_token(token: str) -> dict | None:
    if not SECRET_KEY:
        raise RuntimeError("SECRET_KEY is not configured")

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )

        user_id = payload.get("sub")

        if not isinstance(user_id, str):
            return None

        if not user_id.isdigit() or int(user_id) <= 0:
            return None

        return payload

    except InvalidTokenError:
        return None