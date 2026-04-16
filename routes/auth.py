from fastapi import APIRouter, HTTPException
from database import db
from utils.auth import create_access_token
from passlib.context import CryptContext
from schemas.user_schema import UserRegister

router = APIRouter()
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

@router.post("/register")
async def register(user: UserRegister):
    print("Password:", user.password)
    print("Length:", len(user.password))
    print("Type:", type(user.password))

    hashed_password = pwd_context.hash(user.password)

    new_user = {
        "name": user.name,
        "email": user.email,
        "password": hashed_password
    }
    

    await db.users.insert_one(new_user)

    return {"msg": "User created"}

@router.post("/login")
async def login(user: dict):
    db_user = await db.users.find_one({"email": user["email"]})
    if not db_user or not pwd_context.verify(user["password"], db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"id": str(db_user["_id"]), "role": db_user.get("role", "user")})
    return {"access_token": token}