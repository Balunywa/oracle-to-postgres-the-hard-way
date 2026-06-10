# 04 — Connect to the Target PostgreSQL Database

Before migrating anything, confirm you can reach the target Azure Database for
PostgreSQL and that it is empty.

## Option A — VS Code PostgreSQL extension (recommended)

1. Install the [PostgreSQL extension](https://marketplace.visualstudio.com/items?itemName=ms-ossdata.vscode-pgsql).
2. Open the **PostgreSQL** view in the Activity Bar and **Add Connection**.
3. Enter your server host, database, username, and password. Use SSL
   (`require`) for Azure.
4. Save the connection profile. You can now browse schemas and run SQL from the
   editor, and the extension can drive an assisted Oracle→PostgreSQL migration.

## Option B — psql / any SQL client

```powershell
$env:PGPASSWORD = "<your-password>"
psql "host=<server>.postgres.database.azure.com port=5432 dbname=postgres user=<user> sslmode=require"
```

## Confirm the target is reachable and empty

Run this query against the target:

```sql
SELECT n.nspname AS schema_name, c.relname AS object_name, c.relkind AS kind
FROM   pg_class c
JOIN   pg_namespace n ON n.oid = c.relnamespace
WHERE  n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND  n.nspname NOT LIKE 'pg_%'
ORDER  BY n.nspname, c.relname;
```

An empty result means a clean slate — exactly what you want for the POC.

## Record your connection settings

You will need these in Lab 07. Copy the template and fill it in (the file is
git-ignored so secrets never get committed):

```powershell
Copy-Item app-postgres/.env.example app-postgres/.env
# then edit app-postgres/.env with your PG_HOST / PG_USER / PG_DBNAME
```

Do **not** put the password in `.env` if you can avoid it — Lab 07 passes it at
runtime instead.

Next: [05 — Migrate the Schema](05-schema-migration.md)
