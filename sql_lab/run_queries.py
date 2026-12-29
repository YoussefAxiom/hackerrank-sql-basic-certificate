#!/usr/bin/env python3
"""Run the practice queries against a throwaway SQLite database and check the results.

Each query in queries.json carries the rows it must return. The database is built in
memory from schema.sql and data.sql every run, so nothing is left behind and the
expected rows cannot drift with a stale file.

    python3 run_queries.py            # exits 1 if any query returns something else
"""

import json
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def build():
    connection = sqlite3.connect(":memory:")
    for name in ("schema.sql", "data.sql"):
        connection.executescript((HERE / name).read_text(encoding="utf-8"))
    return connection


def load_queries(path=None):
    return json.loads(Path(path or HERE / "queries.json").read_text(encoding="utf-8"))


def normalise(rows):
    """sqlite returns tuples; compare on tuples of plain values so types are visible."""
    return [tuple(row) for row in rows]


def run(connection, query):
    return normalise(connection.execute(query["sql"]).fetchall())


def check(connection, queries):
    problems = []
    for query in queries:
        actual = run(connection, query)
        expected = [tuple(row) for row in query["expected"]]
        if actual != expected:
            problems.append((query["name"], expected, actual))
    return problems


def main(argv):
    queries = load_queries(argv[1] if len(argv) > 1 else None)
    connection = build()
    problems = check(connection, queries)

    for query in queries:
        rows = run(connection, query)
        print(f"[{len(rows):>2} rows] {query['name']}  ({query['teaches']})")
        for row in rows:
            print("           ", row)

    if problems:
        print(f"\n{len(problems)} query/queries did not match:")
        for name, expected, actual in problems:
            print(f"  - {name}\n      expected {expected}\n      actual   {actual}")
        return 1
    print(f"\nall {len(queries)} queries return exactly the expected rows")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
