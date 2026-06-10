# 09 — Cleaning Up

Tear down everything created during the labs.

## Stop and remove the containers

From the repository root:

```powershell
# Oracle + Oracle-backed app (defined in docker-compose.yml)
docker compose down

# The converted PostgreSQL app (started with docker run)
docker rm -f products-app-pg
```

## Remove the Oracle data volume (optional)

This deletes the seeded Oracle database so a future `docker compose up` starts
fresh:

```powershell
docker volume rm oracle-migration-demo_oracle-data
```

## Remove the images (optional)

```powershell
docker rmi products-app-pg
docker rmi gvenzl/oracle-free:slim
```

## Clean up the target PostgreSQL database

If you want to reset the Azure target, drop the migrated objects:

```sql
DROP FUNCTION IF EXISTS fn_total_inventory_value();
DROP VIEW     IF EXISTS v_product_summary;
DROP TABLE    IF EXISTS products;
```

## Local artifacts

If you experimented with a local Python virtual environment, remove it:

```powershell
Remove-Item -Recurse -Force app/.venv -ErrorAction SilentlyContinue
```

That's it — your laptop and target database are back to their original state.

Thanks for working through **Oracle to Azure PostgreSQL — The Hard Way**.
