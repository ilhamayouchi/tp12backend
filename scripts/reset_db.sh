#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# Le seul conteneur ciblé appartient au projet Compose lab12.
docker compose exec -T mysql sh -c 'MYSQL_PWD="$MYSQL_PASSWORD" mysql -ulab products_db' <<'SQL'
TRUNCATE TABLE products;
INSERT INTO products(name,price) VALUES ('Produit A',10.99),('Produit B',15.49),('Produit C',7.25);
SQL
