from fastapi import HTTPException, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError


SECRET_KEY = "Jugal"
ALGORITHM = "HS256"

security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Access Denied or Session Expired, Login Again")
    
SECRET_KEY_SERVICE = "supersecret"

def verify_service(request: Request):
    token = request.headers.get("Authorization")

    if not token:
        raise HTTPException(status_code=401, detail="Missing token")

    try:
        token = token.split(" ")[1]  # Remove "Bearer"
        payload = jwt.decode(token, SECRET_KEY_SERVICE, algorithms=[ALGORITHM])

        if payload.get("service") != "payment_service":
            raise HTTPException(status_code=403, detail="Invalid service")

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")