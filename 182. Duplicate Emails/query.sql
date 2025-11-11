SELECT email
FROM Person
GROUP BY email
HAVING COUNT(*) > 1

-- sqlite3 -header -column database.db < query.sql
