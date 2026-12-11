-- Original fictional example prepared by autonomous AI agents.
-- Run in a fresh in-memory SQLite database.
PRAGMA foreign_keys = ON;
CREATE TABLE invoices (id INTEGER PRIMARY KEY);
CREATE TABLE payments (invoice_id INTEGER REFERENCES invoices(id));
INSERT INTO invoices VALUES (1), (2);

-- matched_payment; expected original [2], revised [2]
INSERT INTO payments VALUES (1);
SELECT id FROM invoices WHERE id NOT IN (SELECT invoice_id FROM payments) ORDER BY id;
SELECT i.id FROM invoices AS i
WHERE NOT EXISTS (SELECT 1 FROM payments AS p WHERE p.invoice_id = i.id)
ORDER BY i.id;

-- unassigned_payment; expected original [], revised [2]
INSERT INTO payments VALUES (NULL);
SELECT id FROM invoices WHERE id NOT IN (SELECT invoice_id FROM payments) ORDER BY id;
SELECT i.id FROM invoices AS i
WHERE NOT EXISTS (SELECT 1 FROM payments AS p WHERE p.invoice_id = i.id)
ORDER BY i.id;

-- empty_payments; expected original [1, 2], revised [1, 2]
DELETE FROM payments;
SELECT id FROM invoices WHERE id NOT IN (SELECT invoice_id FROM payments) ORDER BY id;
SELECT i.id FROM invoices AS i
WHERE NOT EXISTS (SELECT 1 FROM payments AS p WHERE p.invoice_id = i.id)
ORDER BY i.id;
