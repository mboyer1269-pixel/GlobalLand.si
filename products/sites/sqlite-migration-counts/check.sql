CREATE TABLE expected(post TEXT, topic TEXT, category TEXT);
CREATE TABLE imported(post TEXT, topic TEXT, category TEXT);
INSERT INTO expected VALUES
 ('01','101','Help'), ('02','101','Help'), ('03','102','Help');
INSERT INTO imported VALUES
 ('01','101','Help'), ('02','101','Help'), ('01','101','Help');

SELECT (SELECT count(*) FROM expected) AS planned,
       (SELECT count(*) FROM imported) AS actual;

WITH changes(post,topic,category,delta) AS (
 SELECT *, -1 FROM expected
 UNION ALL
 SELECT *, 1 FROM imported
)
SELECT post, topic, category, sum(delta) AS extra
FROM changes
GROUP BY post, topic, category
HAVING sum(delta) <> 0
ORDER BY post, topic, category;
