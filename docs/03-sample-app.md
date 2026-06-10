# 03 — Build and Run the Sample App on Oracle

Now you run a small **FastAPI** web service that reads and writes the Oracle
database using the `oracledb` driver. The app deliberately uses Oracle-specific
SQL so the code conversion in Lab 07 is meaningful.

## The app

Source: [`app/`](../app)

- [`main.py`](../app/main.py) — FastAPI endpoints
- [`db.py`](../app/db.py) — `oracledb` connection pool
- [`Dockerfile`](../app/Dockerfile) — containerizes the app

Oracle-specific SQL used by the app:

| Endpoint | Oracle feature exercised |
| --- | --- |
| `GET /products` | `FETCH FIRST :n ROWS ONLY`, named binds |
| `GET /products/{id}` | named bind `:product_id` |
| `POST /products` | `RETURNING id INTO :var`, `SYSTIMESTAMP` |
| `GET /summary` | reads the `v_product_summary` view |
| `GET /inventory-value` | `SELECT fn_total_inventory_value() FROM DUAL` |

> The app runs **in a container** rather than directly on your host. This avoids
> needing native Oracle/Postgres client wheels on every OS/architecture, and it
> is how `docker-compose.yml` wires the app to Oracle over the internal network
> (DSN `oracle:1521/FREEPDB1`).

## Build and run

```powershell
docker compose up -d --build app
docker logs --tail 10 products-app    # expect: "Application startup complete."
```

The app is now on <http://localhost:8000>.

## Exercise the endpoints

```powershell
Invoke-RestMethod http://localhost:8000/products        | ConvertTo-Json -Depth 4
Invoke-RestMethod http://localhost:8000/summary         | ConvertTo-Json
Invoke-RestMethod http://localhost:8000/inventory-value | ConvertTo-Json
```

Create a row to exercise the write path (`RETURNING ... INTO` + `SYSTIMESTAMP`):

```powershell
$body = @{ name = "USB-C Hub"; category = "Electronics"; price = 45.0; in_stock = $true } | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:8000/products -Method Post -ContentType "application/json" -Body $body
```

Interactive API docs are at <http://localhost:8000/docs>.

You now have a working Oracle application. Time to migrate it.

Next: [04 — Connect to the Target PostgreSQL Database](04-target-postgres.md)
