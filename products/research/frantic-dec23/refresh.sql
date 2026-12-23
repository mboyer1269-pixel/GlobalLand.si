UPDATE listing SET state = CASE
 WHEN NOT EXISTS (SELECT 1 FROM snapshot s WHERE s.url=listing.url) THEN 'unlisted'
 WHEN cents=0 THEN 'noncash'
 ELSE 'verify terms' END;
