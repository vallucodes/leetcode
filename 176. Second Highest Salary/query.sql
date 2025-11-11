-- case 100, 100: DISTINCT collapses it to one row
-- which is why OFFSET is pointing to empty row returning null

SELECT (
	SELECT DISTINCT salary
	FROM Employee
	ORDER BY salary DESC
	LIMIT 1 OFFSET 1
) AS SecondHighestSalary
