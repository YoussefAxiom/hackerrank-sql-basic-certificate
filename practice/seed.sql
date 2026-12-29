INSERT INTO departments (id, name) VALUES
 (1,'Engineering'),(2,'Sales'),(3,'Support'),(4,'Empty');

INSERT INTO employees (id, name, department_id, salary, hired_on) VALUES
 (1,'Youssef',1,12000,'2024-02-01'),
 (2,'Mona',1,15000,'2022-06-15'),
 (3,'Ali',2,9000,'2023-01-10'),
 (4,'Sara',2,11000,'2021-11-05'),
 (5,'Omar',3,7000,'2024-08-20'),
 (6,'Nada',3,8500,'2020-03-30'),
 (7,'Hassan',NULL,6000,'2024-12-01');

INSERT INTO orders (id, employee_id, amount, created_at) VALUES
 (1,1,250,'2026-01-05'),(2,1,150,'2026-01-19'),
 (3,2,900,'2026-02-02'),(4,3,50,'2026-02-11'),
 (5,3,75,'2026-03-01'),(6,5,400,'2026-03-09');
