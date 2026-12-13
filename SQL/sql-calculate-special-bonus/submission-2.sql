SELECT employee_id, salary AS bonus
FROM employees
WHERE name NOT LIKE 'M%' AND employee_id % 2 != 0
union all
SELECT employee_id, 0 AS bonus
FROM employees
WHERE name  LIKE 'M%' or employee_id % 2 = 0
order by employee_id