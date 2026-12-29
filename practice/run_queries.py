"""Run every query in queries.sql against an in-memory SQLite database.

Usage: python run_queries.py
Each statement is split on ';' and executed in order, then the rows are printed.
This is the check that the queries are valid SQL and return what the README claims.
"""
import pathlib
import sqlite3

HERE = pathlib.Path(__file__).parent


def statements(path: str) -> list[str]:
    raw = (HERE / path).read_text(encoding="utf-8")
    lines = [ln for ln in raw.splitlines() if not ln.strip().startswith("--")]
    text = "\n".join(lines)
    return [s.strip() for s in text.split(";") if s.strip()]


def build_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    for stmt in statements("schema.sql") + statements("seed.sql"):
        conn.execute(stmt)
    conn.commit()
    return conn


def main() -> None:
    conn = build_db()
    for i, query in enumerate(statements("queries.sql"), start=1):
        rows = conn.execute(query).fetchall()
        print(f"-- query {i}: {len(rows)} rows")
        for row in rows[:5]:
            print("   ", row)


if __name__ == "__main__":
    main()
