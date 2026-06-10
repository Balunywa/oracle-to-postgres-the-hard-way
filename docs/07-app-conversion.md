# 07 — Convert the Application Code

The database is migrated; now migrate the application. Compare the two versions
side by side:

- Oracle version: [`app/`](../app) (`oracledb`)
- PostgreSQL version: [`app-postgres/`](../app-postgres) (`psycopg`)

## Driver and SQL conversions

| Concern | Oracle (`app/`) | PostgreSQL (`app-postgres/`) |
| --- | --- | --- |
| Driver | `oracledb` | `psycopg` (v3) + `psycopg_pool` |
| Pool | `oracledb.create_pool(user, password, dsn=...)` | `ConnectionPool(conninfo="host=... dbname=...")` |
| Bind params | named `:name` | `%(name)s` |
| Row limit | `FETCH FIRST :n ROWS ONLY` | `LIMIT %(n)s` |
| Insert + id | `RETURNING id INTO :var` (out bind) | `RETURNING id` then `cur.fetchone()` |
| Current time | `SYSTIMESTAMP` | `now()` |
| Call a function | `SELECT fn() FROM DUAL` | `SELECT fn()` (no `DUAL`) |
| Boolean flag | pass `1`/`0` | pass Python `True`/`False` |
| Connection | `pool.acquire()` + `cursor()` | `pool.connection()` + `conn.execute(...)` |

Open [`app/main.py`](../app/main.py) and [`app-postgres/main.py`](../app-postgres/main.py)
together to see each of these applied. The HTTP API, Pydantic models, and
business logic are **unchanged** — only the data-access layer differs.

> **Assisted option:** The VS Code PostgreSQL extension includes an
> Oracle→PostgreSQL *application code* converter. Point it at `app/` and it
> produces a converted codebase plus coding notes. Reviewing it against the
> hand-converted `app-postgres/` is a great way to validate both.

## Run the converted app against PostgreSQL

The converted app reads its connection from environment variables. Pass the
password at runtime so it never lands in a file or image:

```powershell
cd app-postgres
Copy-Item .env.example .env    # edit PG_HOST / PG_USER / PG_DBNAME if not done in Lab 04

# Build the image
docker build -t products-app-pg .

# Prompt for the password securely, then run
$sec = Read-Host "PostgreSQL password" -AsSecureString
$pw  = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto(
         [System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec))
docker rm -f products-app-pg 2>$null
docker run -d --name products-app-pg -p 8001:8000 --env-file .env -e PG_PASSWORD="$pw" products-app-pg
$pw = $null

docker logs --tail 8 products-app-pg   # expect "Application startup complete." and no auth errors
```

The converted app is now on <http://localhost:8001>.

Next: [08 — Verify the Migration](08-verification.md)
