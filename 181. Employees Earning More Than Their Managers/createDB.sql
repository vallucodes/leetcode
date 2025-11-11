CREATE TABLE Employee (
    Id INTEGER PRIMARY KEY,
    Name TEXT,
    Salary INTEGER,
    ManagerId INTEGER
);

INSERT INTO Employee (Id, Name, Salary, ManagerId) VALUES
(1, 'Joe', 70, 3),
(2, 'Henry', 80, 4),
(3, 'Sam', 60, Null),
(4, 'Max', 90, Null);

-- rm database.db; sqlite3 database.db < createDB.sql
