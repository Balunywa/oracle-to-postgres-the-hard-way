-- Seed data for the Products demo app.
ALTER SESSION SET CONTAINER = FREEPDB1;

INSERT INTO APPUSER.products (name, category, price, in_stock) VALUES ('Laptop Pro 15',      'Electronics', 1899.99, 1);
INSERT INTO APPUSER.products (name, category, price, in_stock) VALUES ('Wireless Mouse',     'Electronics', 29.99,   1);
INSERT INTO APPUSER.products (name, category, price, in_stock) VALUES ('Mechanical Keyboard','Electronics', 119.50,  1);
INSERT INTO APPUSER.products (name, category, price, in_stock) VALUES ('Standing Desk',      'Furniture',   549.00,  1);
INSERT INTO APPUSER.products (name, category, price, in_stock) VALUES ('Ergo Chair',         'Furniture',   389.00,  0);
INSERT INTO APPUSER.products (name, category, price, in_stock) VALUES ('Notebook A5',        'Stationery',  4.99,    1);
INSERT INTO APPUSER.products (name, category, price, in_stock) VALUES ('Gel Pen Pack',       'Stationery',  7.25,    1);

COMMIT;
