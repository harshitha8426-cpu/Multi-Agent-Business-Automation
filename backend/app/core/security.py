from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.config import settings
from app.database import get_db
from app.models import User

_hasher = PasswordHash.recommended()
_bearer = HTTPBearer()

def hash_password(value: str) -> str:
    return _hasher.hash(value)

def verify_password(value: str, hashed: str) -> bool:
    return _hasher.verify(value, hashed)

def create_access_token(user: User) -> str:
    payload = {"sub": user.id, "exp": datetime.now(timezone.utc) + timedelta(hours=8)}
    return jwt.encode(payload, settings.secret_key, algorithm="HS256")

def get_current_user(creds: HTTPAuthorizationCredentials = Depends(_bearer), db: Session = Depends(get_db)):
    try:
        data = jwt.decode(creds.credentials, settings.secret_key, algorithms=["HS256"])
        user = db.get(User, data["sub"])
        if user is None:
            raise ValueError()
        return user
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
