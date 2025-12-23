from fastapi import HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials

API_TOKEN = "appscrip-secret"

def verify_token(credentials: HTTPAuthorizationCredentials):
    if credentials.credentials != API_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing token",
        )
