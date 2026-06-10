# 06 — Migrate the Data

With the schema in place, move the rows. For this small POC you insert the seven
products directly; the same principles scale to bulk tools.

## The data conversion

The only value that changes shape is the stock flag:

| Oracle `in_stock` | PostgreSQL `in_stock` |
| --- | --- |
| `1` | `true` |
| `0` | `false` |

You also **preserve the original IDs** so foreign keys / external references
stay valid, which means you must afterwards advance the identity sequence past
the highest inserted ID.

## Load the rows

Run against the target (VS Code extension or `psql`):

```sql
INSERT INTO products (id, name, category, price, in_stock) VALUES
    (1, 'Laptop Pro 15',       'Electronics', 1899.99, true),
    (2, 'Wireless Mouse',      'Electronics', 29.99,   true),
    (3, 'Mechanical Keyboard', 'Electronics', 119.50,  true),
    (4, 'Standing Desk',       'Furniture',   549.00,  true),
    (5, 'Ergo Chair',          'Furniture',   389.00,  false),
    (6, 'Notebook A5',         'Stationery',  4.99,    true),
    (7, 'Gel Pen Pack',        'Stationery',  7.25,    true);

-- Critical: advance the IDENTITY sequence so future inserts don't collide.
SELECT setval(
    pg_get_serial_sequence('products', 'id'),
    (SELECT MAX(id) FROM products)
);
```

> **Why `setval`?** You inserted explicit IDs (1–7), but the identity column's
> internal sequence still starts at 1. Without `setval`, the next
> auto-generated insert would try `id = 1` and fail the primary key. This is one
> of the most common gotchas when migrating identity/sequence data.

## Bulk alternatives (for larger datasets)

- **`COPY` / `\copy`** from CSV — fastest for plain table data.
- **`ora2pg`** — open-source, exports Oracle schema + data to PostgreSQL.
- **Azure Database Migration Service** — managed, for production cutovers.

## Verify counts and values

```sql
SELECT 'row_count' AS metric, COUNT(*)::text AS value FROM products
UNION ALL
SELECT 'inventory_value', fn_total_inventory_value()::text
UNION ALL
SELECT 'electronics_avg_price', ROUND(avg_price, 2)::text
FROM   v_product_summary WHERE category = 'Electronics';
```

Expected: `row_count = 7`, `inventory_value = 2610.72`,
`electronics_avg_price = 683.16` — identical to Oracle in Lab 02.

Next: [07 — Convert the Application Code](07-app-conversion.md)
