from fastapi import Depends,HTTPException
from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from app.config.jwt_token import decode_access_token

securiity=HTTPBearer()

async def requere_user_id(credentitials:HTTPAuthorizationCredentials=Depends(securiity)):
    try:
        payload=decode_access_token(credentitials.credentials)
        return int(payload["user_id"])
    except Exception:
        raise HTTPException(status_code=401,detail="Unauthorized")
