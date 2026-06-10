# 08 — Verify the Migration

A migration is only done when the new stack produces the **same results** as the
old one. Compare the Oracle app (port 8000) with the PostgreSQL app (port 8001).

## Compare read endpoints

```powershell
# Oracle
Invoke-RestMethod http://localhost:8000/summary         | ConvertTo-Json
Invoke-RestMethod http://localhost:8000/inventory-value | ConvertTo-Json

# PostgreSQL
Invoke-RestMethod http://localhost:8001/summary         | ConvertTo-Json
Invoke-RestMethod http://localhost:8001/inventory-value | ConvertTo-Json
```

Both should report:

- `inventory-value` → `2610.72`
- `summary` → Electronics avg `683.16`, Furniture `469.0`, Stationery `6.12`

## Test the write path on PostgreSQL

This exercises the converted `INSERT ... RETURNING id` and `now()` default, plus
the identity sequence you fixed in Lab 06:

```powershell
$body = @{ name = "USB-C Hub"; category = "Electronics"; price = 45.0; in_stock = $true } | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:8001/products -Method Post -ContentType "application/json" -Body $body
```

The response should include a newly generated `id` (e.g. `8`) and a
`created_at` timestamp — proof the identity column and default work.

Confirm it persisted, then clean up the test row:

```sql
SELECT id, name FROM products WHERE name = 'USB-C Hub';
DELETE FROM products WHERE name = 'USB-C Hub';
SELECT setval(pg_get_serial_sequence('products','id'), (SELECT MAX(id) FROM products));
```

## Migration checklist

- [ ] Schema objects created (table, view, function)
- [ ] Row counts match the source
- [ ] View output matches
- [ ] Function output matches
- [ ] App read endpoints return identical data
- [ ] App write path generates IDs correctly
- [ ] No Oracle-specific SQL remains in the converted app

If every box is checked, you have completed a full Oracle → Azure PostgreSQL
migration POC.

Next: [09 — Cleaning Up](09-cleanup.md)
