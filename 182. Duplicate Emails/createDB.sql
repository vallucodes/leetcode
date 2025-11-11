CREATE TABLE Person (
    Id INTEGER PRIMARY KEY,
    email TEXT
);

INSERT INTO Person (Id, email) VALUES
(1, 'a@b.com'),
(2, 'c@d.com'),
(3, 'a@b.com'),
(4, 'b@b.com');

-- rm database.db; sqlite3 database.db < createDB.sql
