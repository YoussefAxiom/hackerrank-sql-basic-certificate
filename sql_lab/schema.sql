CREATE TABLE students (
    id            INTEGER PRIMARY KEY,
    name          TEXT    NOT NULL,
    city          TEXT    NOT NULL,
    enrolled_year INTEGER NOT NULL
);

CREATE TABLE enrollments (
    id         INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id),
    course     TEXT    NOT NULL,
    grade      INTEGER NOT NULL CHECK (grade BETWEEN 0 AND 100)
);
