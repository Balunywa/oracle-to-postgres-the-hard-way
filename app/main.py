"""Products demo web app (FastAPI) backed by Oracle Database Free.

This app deliberately uses Oracle-specific SQL so it is a realistic subject
for the Oracle -> PostgreSQL migration tooling:
  * named bind variables (:name)
  * SYSTIMESTAMP
  * FETCH FIRST ... ROWS ONLY
  * sequence/trigger-generated primary keys
  * a PL/SQL function called via SELECT ... FROM DUAL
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


app = FastAPI(title="Products Demo (Oracle)", lifespan=lifespan)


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
        FETCH FIRST :row_limit ROWS ONLY
    """
    with get_pool().acquire() as conn:
        cur = conn.cursor()
        cur.execute(sql, row_limit=limit)
        return [_row_to_product(r) for r in cur.fetchall()]


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    sql = """
        SELECT id, name, category, price, in_stock, created_at
        FROM   products
        WHERE  id = :product_id
    """
    with get_pool().acquire() as conn:
        cur = conn.cursor()
        cur.execute(sql, product_id=product_id)
        row = cur.fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return _row_to_product(row)


@app.post("/products", response_model=Product, status_code=201)
def create_product(product: ProductIn):
    insert_sql = """
        INSERT INTO products (name, category, price, in_stock, created_at)
        VALUES (:name, :category, :price, :in_stock, SYSTIMESTAMP)
        RETURNING id INTO :new_id
    """
    with get_pool().acquire() as conn:
        cur = conn.cursor()
        new_id = cur.var(int)
        cur.execute(
            insert_sql,
            name=product.name,
            category=product.category,
            price=product.price,
            in_stock=1 if product.in_stock else 0,
            new_id=new_id,
        )
        conn.commit()
        product_id = new_id.getvalue()[0]
    return get_product(product_id)


@app.get("/summary")
def category_summary():
    sql = """
        SELECT category, product_count, avg_price
        FROM   v_product_summary
        ORDER  BY category
    """
    with get_pool().acquire() as conn:
        cur = conn.cursor()
        cur.execute(sql)
        return [
            {"category": r[0], "product_count": r[1], "avg_price": float(r[2] or 0)}
            for r in cur.fetchall()
        ]


@app.get("/inventory-value")
def inventory_value():
    sql = "SELECT fn_total_inventory_value() FROM DUAL"
    with get_pool().acquire() as conn:
        cur = conn.cursor()
        cur.execute(sql)
        total = cur.fetchone()[0]
    return {"total_inventory_value": float(total)}
