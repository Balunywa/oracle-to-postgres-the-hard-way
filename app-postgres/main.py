"""Products demo web app (FastAPI) backed by PostgreSQL (Azure / Horizon).

Converted from the Oracle version. Oracle -> PostgreSQL SQL conversions:
  * named binds :name              -> %(name)s (psycopg)
  * SYSTIMESTAMP                   -> now()  (or column default)
  * FETCH FIRST :n ROWS ONLY       -> LIMIT %(n)s
  * RETURNING id INTO :new_id      -> RETURNING id (read from cursor)
  * SELECT fn() FROM DUAL          -> SELECT fn()  (no DUAL in Postgres)
  * in_stock 0/1                   -> native boolean
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from db import close_pool, get_pool


class ProductIn(BaseModel):
    name: str
    category: str | None = None
    price: float = 0
    in_stock: bool = True


class Product(ProductIn):
    id: int
    created_at: str


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_pool()  # warm up the pool at startup
    yield
    close_pool()


app = FastAPI(title="Products Demo (PostgreSQL)", lifespan=lifespan)


def _row_to_product(row) -> Product:
    return Product(
        id=row[0],
        name=row[1],
        category=row[2],
        price=float(row[3]),
        in_stock=bool(row[4]),
        created_at=row[5].isoformat() if row[5] else "",
    )


@app.get("/products", response_model=list[Product])
def list_products(limit: int = 50):
    sql = """
        SELECT id, name, category, price, in_stock, created_at
        FROM   products
        ORDER  BY id
        LIMIT %(row_limit)s
    """
    with get_pool().connection() as conn:
        cur = conn.execute(sql, {"row_limit": limit})
        return [_row_to_product(r) for r in cur.fetchall()]


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    sql = """
        SELECT id, name, category, price, in_stock, created_at
        FROM   products
        WHERE  id = %(product_id)s
    """
    with get_pool().connection() as conn:
        cur = conn.execute(sql, {"product_id": product_id})
        row = cur.fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return _row_to_product(row)


@app.post("/products", response_model=Product, status_code=201)
def create_product(product: ProductIn):
    insert_sql = """
        INSERT INTO products (name, category, price, in_stock, created_at)
        VALUES (%(name)s, %(category)s, %(price)s, %(in_stock)s, now())
        RETURNING id
    """
    with get_pool().connection() as conn:
        cur = conn.execute(
            insert_sql,
            {
                "name": product.name,
                "category": product.category,
                "price": product.price,
                "in_stock": product.in_stock,
            },
        )
        product_id = cur.fetchone()[0]
        conn.commit()
    return get_product(product_id)


@app.get("/summary")
def category_summary():
    sql = """
        SELECT category, product_count, avg_price
        FROM   v_product_summary
        ORDER  BY category
    """
    with get_pool().connection() as conn:
        cur = conn.execute(sql)
        return [
            {"category": r[0], "product_count": r[1], "avg_price": float(r[2] or 0)}
            for r in cur.fetchall()
        ]


@app.get("/inventory-value")
def inventory_value():
    sql = "SELECT fn_total_inventory_value()"
    with get_pool().connection() as conn:
        cur = conn.execute(sql)
        total = cur.fetchone()[0]
    return {"total_inventory_value": float(total)}
