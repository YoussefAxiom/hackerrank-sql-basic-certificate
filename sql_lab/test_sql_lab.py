import unittest

import run_queries


class SqlLabTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.queries = run_queries.load_queries()
        cls.connection = run_queries.build()

    def test_six_queries_are_defined(self):
        self.assertEqual(len(self.queries), 6)

    def test_every_query_matches_its_expected_rows(self):
        self.assertEqual(run_queries.check(self.connection, self.queries), [])

    def test_every_query_has_a_name_and_a_lesson(self):
        for query in self.queries:
            self.assertTrue(query["name"].strip())
            self.assertTrue(query["teaches"].strip())

    def test_a_wrong_expectation_is_caught(self):
        broken = dict(self.queries[0], expected=[["Nobody", 1999]])
        problems = run_queries.check(self.connection, [broken])
        self.assertEqual(len(problems), 1)
        self.assertEqual(problems[0][0], broken["name"])

    def test_the_database_is_rebuilt_each_time(self):
        first = run_queries.build()
        first.execute("DELETE FROM enrollments")
        second = run_queries.build()
        self.assertEqual(second.execute("SELECT COUNT(*) FROM enrollments").fetchone()[0], 9)

    def test_students_without_enrollments_is_empty_on_this_data(self):
        self.assertEqual(run_queries.run(self.connection, self.queries[4]), [])

    def test_join_returns_four_strong_results(self):
        self.assertEqual(len(run_queries.run(self.connection, self.queries[2])), 4)


if __name__ == "__main__":
    unittest.main()
