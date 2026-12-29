-- Sample schema used by the queries in queries.sql (SQLite compatible).
CREATE TABLE departments (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE employees (
    id            INTEGER PRIMARY KEY,
    name          TEXT NOT NULL,
    department_id INTEGER REFERENCES departments(id),
    salary        INTEGER NOT NULL,
    hired_on      TEXT NOT NULL
);

CREATE TABLE orders (
    id          INTEGER PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(id),
    amount      INTEGER NOT NULL,
    created_at  TEXT NOT NULL
);
