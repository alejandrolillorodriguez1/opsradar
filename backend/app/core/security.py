from pwdlib import PasswordHash
import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import get_settings
password_hash = PasswordHash.recommended()


def hash_password(password) :
    return password_hash.hash(password)


def verify_password(plain_password,hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def create_access_token(user_id):
    settings = get_settings()

    expires_at = datetime.now(timezone.utc) + timedelta(minutes= settings.access_token_expire_minutes)

    payload = {
        "sub": user_id,
        "exp": expires_at,
    }
    return jwt.encode(payload, settings.jwt_secret_key.get_secret_value(), algorithm="HS256")