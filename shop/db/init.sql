-- Prices are whole cents: decimals lose precision when handling money.
CREATE TABLE products (
    id          INTEGER PRIMARY KEY,
    name        TEXT    NOT NULL,
    price_cents INTEGER NOT NULL,
    stock       INTEGER NOT NULL
);

INSERT INTO products (id, name, price_cents, stock) VALUES
    (1, 'T-shirt',  2000, 1000000),
    (2, 'Mug',       900, 1000000),
    (3, 'Hoodie',   4500, 1000000),
    (4, 'Stickers',  300, 1000000),
    (5, 'Poster',   1200, 5);  -- sells out quickly: causes expected rejections
