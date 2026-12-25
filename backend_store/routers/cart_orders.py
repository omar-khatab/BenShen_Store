from fastapi import APIRouter, Depends
from database import get_db
from auth import get_current_user

router = APIRouter()

@router.post("/cart")
def add_to_cart(product_id: int, quantity: int = 1, user = Depends(get_current_user)):
    if not user:
        return {"message": "التوكن غلط، سجل دخول الأول"}
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO cart (user_id, product_id, quantity) VALUES (%s, %s, %s) RETURNING *",
        (user["id"], product_id, quantity)
    )
    item = cur.fetchone()
    conn.commit()
    conn.close()
    return item

@router.get("/cart")
def get_cart(user = Depends(get_current_user)):
    if not user:
        return {"message": "التوكن غلط، سجل دخول الأول"}
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT cart.id, products.name, products.price, cart.quantity,
               products.price * cart.quantity AS subtotal
        FROM cart
        JOIN products ON cart.product_id = products.id
        WHERE cart.user_id = %s
    """, (user["id"],))
    items = cur.fetchall()
    conn.close()
    return items

@router.delete("/cart/{cart_id}")
def delete_from_cart(cart_id: int, user = Depends(get_current_user)):
    if not user:
        return {"message": "التوكن غلط"}
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM cart WHERE id = %s AND user_id = %s RETURNING *", (cart_id, user["id"]))
    deleted = cur.fetchone()
    conn.commit()
    conn.close()
    if deleted:
        return {"message": "اتمسح من السلة"}
    return {"message": "مش موجود في سلتك"}

@router.post("/orders")
def create_order(user = Depends(get_current_user)):
    if not user:
        return {"message": "التوكن غلط"}
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT cart.product_id, cart.quantity, products.price
        FROM cart
        JOIN products ON cart.product_id = products.id
        WHERE cart.user_id = %s
    """, (user["id"],))
    cart_items = cur.fetchall()
    if not cart_items:
        conn.close()
        return {"message": "السلة فاضية"}
    total = sum(item["price"] * item["quantity"] for item in cart_items)
    cur.execute(
        "INSERT INTO orders (user_id, total) VALUES (%s, %s) RETURNING *",
        (user["id"], total)
    )
    order = cur.fetchone()
    for item in cart_items:
        cur.execute(
            "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (%s, %s, %s, %s)",
            (order["id"], item["product_id"], item["quantity"], item["price"])
        )
    cur.execute("DELETE FROM cart WHERE user_id = %s", (user["id"],))
    conn.commit()
    conn.close()
    return {"message": "الطلب اتعمل", "order": order}

@router.get("/orders")
def get_my_orders(user = Depends(get_current_user)):
    if not user:
        return {"message": "التوكن غلط"}
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders WHERE user_id = %s ORDER BY id DESC", (user["id"],))
    orders = cur.fetchall()
    conn.close()
    return orders