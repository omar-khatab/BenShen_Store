import bcrypt
import jwt
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from database import get_db
from auth import SECRET_KEY, get_current_user

router = APIRouter()

class UserRegister(BaseModel):
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

@router.post("/register")
def register(user: UserRegister):
    hashed = bcrypt.hashpw(user.password.encode(), bcrypt.gensalt()).decode()
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s) RETURNING id, name, email",
            (user.name, user.email, hashed)
        )
        new_user = cur.fetchone()
        conn.commit()
        conn.close()
        return new_user
    except Exception as e:
        conn.close()
        return {"message": "الايميل ده متسجل قبل كده"}

@router.post("/login")
def login(user: UserLogin):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email = %s", (user.email,))
    db_user = cur.fetchone()
    conn.close()
    if not db_user:
        return {"message": "الايميل مش متسجل"}
    if bcrypt.checkpw(user.password.encode(), db_user["password"].encode()):
        payload = {
            "id": db_user["id"],
            "email": db_user["email"],
            "exp": datetime.utcnow() + timedelta(hours=2)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        return {"message": "دخلت صح", "token": token}
    else:
        return {"message": " الباسورد غلط"}

@router.get("/profile")
def profile(user = Depends(get_current_user)):
    if not user:
        return {"message": "التوكن غلط أو منتهي"}
    return {"message": "التوكن صح", "user": user}