from datetime import datetime, timedelta

import bcrypt
import jwt

SECRET_KEY = "XYZ1234-foysal-jwt-2026"
ALGORITHM = "HS256"

def encode_access_token(user_id: int, email: str):
    exp = datetime.now() + timedelta(hours=24)
    payload = {"user_id": user_id, "email": email, "exp": exp}
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def decode_access_token(token:str):
    decode=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    return decode


def hash_password(password:str):
    salt=bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"),salt).decode("utf-8")

def verify_password(password:str,hash_password:str):
    return bcrypt.checkpw(password.encode("utf-8"),hash_password.encode("utf-8"))
