-- 10 queries that cover the SQL (Basic) skill areas:
-- filtering, aggregation, grouping, ordering, joins and subqueries.

-- 1. Every employee with their department name (LEFT JOIN keeps the one with no department).
SELECT e.name, COALESCE(d.name, 'Unassigned') AS department
FROM employees e
LEFT JOIN departments d ON d.id = e.department_id
ORDER BY e.name;

-- 2. Head count per department, including departments with nobody in them.
SELECT d.name AS department, COUNT(e.id) AS head_count
FROM departments d
LEFT JOIN employees e ON e.department_id = d.id
GROUP BY d.name
ORDER BY head_count DESC, department;

-- 3. Average salary per department, only departments with more than one employee.
SELECT d.name AS department, ROUND(AVG(e.salary), 2) AS avg_salary
FROM employees e
JOIN departments d ON d.id = e.department_id
GROUP BY d.name
HAVING COUNT(e.id) > 1
ORDER BY avg_salary DESC;

-- 4. The three best paid employees.
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 3;

-- 5. Employees hired in 2024.
SELECT name, hired_on FROM employees WHERE hired_on LIKE '2024-%' ORDER BY hired_on;

-- 6. Total order value per employee, including employees with no orders.
SELECT e.name, COALESCE(SUM(o.amount), 0) AS total_amount
FROM employees e
LEFT JOIN orders o ON o.employee_id = e.id
GROUP BY e.name
ORDER BY total_amount DESC;

-- 7. Employees who never placed an order.
SELECT e.name
FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.employee_id = e.id)
ORDER BY e.name;

-- 8. Employees earning more than the company average.
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees)
ORDER BY salary DESC;

-- 9. Month by month order totals for 2026.
SELECT substr(created_at, 1, 7) AS month, SUM(amount) AS total
FROM orders
WHERE created_at >= '2026-01-01' AND created_at < '2027-01-01'
GROUP BY month
ORDER BY month;

-- 10. Each department with its highest paid employee.
SELECT d.name AS department, e.name AS top_earner, e.salary
FROM employees e
JOIN departments d ON d.id = e.department_id
WHERE e.salary = (SELECT MAX(e2.salary) FROM employees e2 WHERE e2.department_id = e.department_id)
ORDER BY department;
