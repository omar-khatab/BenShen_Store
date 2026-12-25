from fastapi import APIRouter, Depends
from pydantic import BaseModel
from auth import require_admin
from database import get_db

router = APIRouter()

class Product(BaseModel):
    name: str
    price: int

@router.get("/products")
def get_products(search: str = None, min_price: int = None, max_price: int = None, sort: str = None):
    conn = get_db()
    cur = conn.cursor()
    query = "SELECT * FROM products WHERE 1=1"
    params = []
    if search:
        query += " AND name ILIKE %s"
        params.append(f"%{search}%")
    if min_price is not None:
        query += " AND price >= %s"
        params.append(min_price)
    if max_price is not None:
        query += " AND price <= %s"
        params.append(max_price)
    if sort == "price_asc":
        query += " ORDER BY price ASC"
    elif sort == "price_desc":
        query += " ORDER BY price DESC"
    elif sort == "newest":
        query += " ORDER BY id DESC"
    cur.execute(query, tuple(params))
    rows = cur.fetchall()
    conn.close()
    return rows

@router.get("/products/{product_id}")
def get_one_product(product_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE id = %s", (product_id,))
    product = cur.fetchone()
    conn.close()
    if product:
        return product
    return {"message": "المنتج مش موجود"}

@router.post("/products")
def add_product(product: Product, admin=Depends(require_admin)):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO products (name, price) VALUES (%s, %s) RETURNING *", (product.name, product.price))
    new_product = cur.fetchone()
    conn.commit()
    conn.close()
    return new_product

@router.put("/products/{product_id}")
def update_product(product_id: int, product: Product, admin=Depends(require_admin)):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE products SET name = %s, price = %s WHERE id = %s RETURNING *", (product.name, product.price, product_id))
    updated_product = cur.fetchone()
    conn.commit()
    conn.close()
    if updated_product:
        return updated_product
    return {"message": "المنتج مش موجود"}

@router.delete("/products/{product_id}")
def delete_product(product_id: int, admin=Depends(require_admin)):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE id = %s RETURNING *", (product_id,))
    deleted_product = cur.fetchone()
    conn.commit()
    conn.close()
    if deleted_product:
        return {"message": "اتمسح بنجاح"}
    return {"message": "المنتج مش موجود"}