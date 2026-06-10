# 02 — Provision the Oracle Source Database

You will stand up **Oracle Database Free 23ai** in a container and seed it with a
small schema that intentionally uses Oracle-specific features — a
sequence/trigger primary key, a view, and a PL/SQL function — so the migration
later is realistic.

## The schema

The seed scripts live in [`db/oracle/`](../db/oracle):

- [`01_schema.sql`](../db/oracle/01_schema.sql) — `products` table, sequence +
  `BEFORE INSERT` trigger for the PK, a `v_product_summary` view, and a PL/SQL
  function `fn_total_inventory_value`.
- [`02_seed.sql`](../db/oracle/02_seed.sql) — seven sample products.

The container image runs any `.sql` placed in `/container-entrypoint-initdb.d`
on first startup, and `docker-compose.yml` mounts `db/oracle` there.

## Start Oracle

From the repository root:

```powershell
docker compose up -d oracle
```

The first run pulls the image (~2 GB) and initializes the database. Watch it
become healthy:

```powershell
docker inspect --format '{{.State.Health.Status}}' oracle-demo
docker logs --tail 20 oracle-demo
```

Wait for `DATABASE IS READY TO USE!` and a health status of `healthy`.

## Connection details

| Setting | Value |
| --- | --- |
| Host / Port | `localhost` / `1521` |
| Service name (PDB) | `FREEPDB1` |
| App user / password | `appuser` / `AppPwd123` |
| Admin user / password | `system` / `SysPwd123` |

> These demo passwords are set in `docker-compose.yml`. Change them for anything
> beyond a throwaway POC.

## Verify the seed

Run the included verification script inside the container:

```powershell
Get-Content db/oracle/verify.sql | docker exec -i oracle-demo `
  sqlplus -s appuser/AppPwd123@//localhost:1521/FREEPDB1
```

You should see seven products, a per-category summary from the view, and a total
inventory value of `2610.72` from the PL/SQL function.

## What just happened (and why it matters for migration)

- **`NUMBER(10)` + sequence + trigger** is the classic Oracle auto-increment
  pattern. PostgreSQL does this with `GENERATED ... AS IDENTITY` — a key
  conversion in Lab 05.
- **`SYSTIMESTAMP`**, **`VARCHAR2`**, and a **`NUMBER(1)` boolean flag** all map
  to different PostgreSQL types/functions.
- A **PL/SQL** function must be rewritten as **PL/pgSQL**.

Next: [03 — Build and Run the Sample App on Oracle](03-sample-app.md)
