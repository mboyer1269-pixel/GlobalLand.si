CREATE TABLE invoices(id INTEGER PRIMARY KEY, customer TEXT, cents INTEGER);
CREATE TABLE notes(invoice_id INTEGER, note TEXT);
INSERT INTO invoices VALUES (1,'A',1200),(2,'A',1200),(3,'B',700);
INSERT INTO notes VALUES (1,'packed'),(1,'checked'),(2,'packed');

-- inflated
SELECT i.customer, SUM(i.cents) FROM invoices i LEFT JOIN notes n ON n.invoice_id=i.id GROUP BY i.customer ORDER BY i.customer;

-- sum_distinct_shortcut
SELECT i.customer, SUM(DISTINCT i.cents) FROM invoices i LEFT JOIN notes n ON n.invoice_id=i.id GROUP BY i.customer ORDER BY i.customer;

-- corrected
WITH note_counts AS (
    SELECT invoice_id, COUNT(*) AS note_count
    FROM notes
    GROUP BY invoice_id
)
SELECT i.customer, SUM(i.cents) AS invoice_cents,
       SUM(COALESCE(n.note_count, 0)) AS notes
FROM invoices AS i
LEFT JOIN note_counts AS n ON n.invoice_id = i.id
GROUP BY i.customer
ORDER BY i.customer;
