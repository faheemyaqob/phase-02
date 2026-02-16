from fastapi import Header, HTTPException, status, Depends
from typing import Optional
from .auth import verify_jwt


def _extract_bearer(authorization: Optional[str]) -> str:
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authorization token")
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authorization header format")
    return parts[1]


def get_current_user(authorization: Optional[str] = Header(None)):
    token = _extract_bearer(authorization)
    payload = verify_jwt(token)
    return {"id": str(payload.get("sub")), "claims": payload}
