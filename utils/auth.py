from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "my_super_secret_key_123456789012345678901234567890" 
ALGORITHM = "HS256"

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=1)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)