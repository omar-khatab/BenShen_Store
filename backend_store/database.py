import psycopg
from psycopg.rows import dict_row

# دي بيانات الاتصال بتاعتك، غير الباسورد لو عندك باسورد مختلف
DB_URL = "postgresql://postgres:1234@localhost:5432/store_db"

def get_db():
    # dict_row دي عشان النتيجة ترجع على شكل dict زي الليستة بتاعتنا
    conn = psycopg.connect(DB_URL, row_factory=dict_row)
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    # جداول المنتجات
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            price INTEGER NOT NULL
        )
    """)
    # جداول المستخدمين
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    # جدول السلة - جديد
    # ده السلة المؤقتة، بتتفضى بعد الشراء
    cur.execute("""
        CREATE TABLE IF NOT EXISTS cart (
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES users(id),
            product_id INT REFERENCES products(id),
            quantity INT DEFAULT 1
        )
    """)

    # جدول الطلبات - جديد
    # ده بيانات الطلب نفسه: مين طلبه، بكام، امتى
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id SERIAL PRIMARY KEY,
            user_id INT REFERENCES users(id),
            total INT,
            status VARCHAR(50) DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT NOW()
        )
    """)
    # جدول منتجات الطلب - جديد
    # ده بيحفظ الطلب كان فيه إيه بالظبط، وبسعر كام وقتها
    # عشان لو سعر المنتج اتغير بعد كده، الطلب القديم يفضل بسعره القديم
    cur.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id SERIAL PRIMARY KEY,
            order_id INT REFERENCES orders(id),
            product_id INT REFERENCES products(id),
            quantity INT,
            price INT
        )
    """)
    conn.commit()
    conn.close()