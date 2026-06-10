SET PAGESIZE 50
SET LINESIZE 120
SET FEEDBACK OFF
PROMPT === Products ===
SELECT id, name, category, price, in_stock FROM products ORDER BY id;
PROMPT === Category summary (view) ===
SELECT * FROM v_product_summary ORDER BY category;
PROMPT === Inventory value (PL/SQL fn) ===
SELECT fn_total_inventory_value() AS total FROM dual;
EXIT
