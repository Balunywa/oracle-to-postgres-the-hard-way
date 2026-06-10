-- Oracle schema for the Products demo app.
-- Runs as SYS during first container initialization.
-- Objects are created in the APPUSER schema (created via APP_USER env var).
ALTER SESSION SET CONTAINER = FREEPDB1;

-- Classic Oracle primary-key pattern: sequence + BEFORE INSERT trigger.
CREATE SEQUENCE APPUSER.products_seq START WITH 1 INCREMENT BY 1 NOCACHE;

CREATE TABLE APPUSER.products (
    id          NUMBER(10)     NOT NULL,
    name        VARCHAR2(100)  NOT NULL,
    category    VARCHAR2(50),
    price       NUMBER(10, 2)  DEFAULT 0 NOT NULL,
    in_stock    NUMBER(1)      DEFAULT 1 NOT NULL,
    created_at  TIMESTAMP      DEFAULT SYSTIMESTAMP NOT NULL,
    CONSTRAINT products_pk PRIMARY KEY (id)
);

CREATE OR REPLACE TRIGGER APPUSER.products_bi
    BEFORE INSERT ON APPUSER.products
    FOR EACH ROW
    WHEN (NEW.id IS NULL)
BEGIN
    :NEW.id := APPUSER.products_seq.NEXTVAL;
END;
/

-- A view to exercise schema migration of derived objects.
CREATE OR REPLACE VIEW APPUSER.v_product_summary AS
SELECT category,
       COUNT(*)    AS product_count,
       AVG(price)  AS avg_price
FROM   APPUSER.products
GROUP  BY category;

-- A PL/SQL function to exercise stored-logic migration.
CREATE OR REPLACE FUNCTION APPUSER.fn_total_inventory_value
    RETURN NUMBER
IS
    v_total NUMBER;
BEGIN
    SELECT NVL(SUM(price), 0)
      INTO v_total
      FROM APPUSER.products
     WHERE in_stock = 1;
    RETURN v_total;
END;
/
