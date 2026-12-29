INSERT INTO students (id, name, city, enrolled_year) VALUES
    (1, 'Aya',    'Cairo',   2024),
    (2, 'Bassem', 'Giza',    2024),
    (3, 'Carim',  'Cairo',   2025),
    (4, 'Dina',   'Alex',    2025),
    (5, 'Ehab',   'Cairo',   2023),
    (6, 'Farah',  'Alex',    2024);

INSERT INTO enrollments (id, student_id, course, grade) VALUES
    (1, 1, 'SQL',        92),
    (2, 1, 'Python',     88),
    (3, 2, 'SQL',        74),
    (4, 3, 'SQL',        96),
    (5, 3, 'Python',     91),
    (6, 4, 'Python',     85),
    (7, 5, 'SQL',        68),
    (8, 5, 'Networking', 79),
    (9, 6, 'Networking', 94);
