CREATE TABLE items(code TEXT, description TEXT, note TEXT);
INSERT INTO items VALUES
 ('0007','Café & Tea','12,50'),
 ('999999999999999999','B < C','=1+1'),
 ('0110','Parts',NULL),
 ('0111','Parts','');
SELECT code AS "Item code",
       description AS "Description",
       coalesce(note,'') AS "Note as supplied",
       CASE WHEN note IS NULL THEN 'yes'
            ELSE 'no' END AS "Note was NULL"
FROM items ORDER BY rowid;
