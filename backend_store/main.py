from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import init_db
from routers import products, users, cart_orders

init_db()

app = FastAPI()

# دي اللي بتسمح للفرونت يكلم الباك اند
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # عنوان الفرونت
    allow_methods=["*"],  # اسمح بـ GET و POST و PUT و DELETE
    allow_headers=["*"],  # اسمح بالـ Authorization Header اللي فيه التوكن
)

app.include_router(products.router)
app.include_router(users.router)
app.include_router(cart_orders.router)

@app.get("/")
def home():
    return {"message": "السيرفر شغال تمام"}