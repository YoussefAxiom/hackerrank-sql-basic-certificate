#!/usr/bin/env python3
"""Check the certificate record before anything downstream trusts it.

A record like this is copied once and then quoted forever, so the cheap failure mode
is a wrong id or a date that never happened. This checks the shape, the id, the URL
that carries it, the holder, the score and the date.

    python3 src/verify_certificate.py                     # the shipped record
    python3 src/verify_certificate.py path/to/record.json
"""

import json
import re
import sys
from datetime import datetime, timezone

REQUIRED = ["certificate_id", "url", "issuer", "title", "skill", "holder",
            "status", "score", "completed_at", "source"]
ID = re.compile(r"^[0-9a-f]{12}$")
URL = re.compile(r"^https://www\.hackerrank\.com/certificates/([0-9a-f]{12})$")


def check(record, now=None):
    problems = []
    for field in REQUIRED:
        if field not in record:
            problems.append(f"missing field: {field}")
    if problems:
        return problems

    certificate_id = str(record["certificate_id"])
    if not ID.match(certificate_id):
        problems.append(f"certificate id {certificate_id!r} is not 12 lowercase hex characters")

    url = str(record["url"])
    match = URL.match(url)
    if not match:
        problems.append(f"{url!r} is not a HackerRank certificate url")
    elif match.group(1) != certificate_id:
        problems.append(f"the url carries {match.group(1)} but the record says {certificate_id}")

    if not str(record["holder"]).strip():
        problems.append("holder is empty")
    if str(record["issuer"]) != "HackerRank":
        problems.append(f"issuer is {record['issuer']!r}, expected HackerRank")
    if record["status"] != "earned":
        problems.append(f"status is {record['status']!r}, so this is not an earned certificate")

    score = record["score"]
    if not isinstance(score, int) or not 0 <= score <= 100:
        problems.append(f"score {score!r} is not an integer percentage")

    try:
        completed = datetime.fromisoformat(str(record["completed_at"]).replace("Z", "+00:00"))
    except ValueError:
        problems.append(f"completed_at {record['completed_at']!r} is not an ISO date or timestamp")
    else:
        now = now or datetime.now(timezone.utc)
        if completed.date() > now.date():
            problems.append(f"completed_at {completed.date().isoformat()} is in the future")

    if not str(record["source"]).strip():
        problems.append("source is empty, so the record cannot be traced back")

    return problems


def main(argv):
    path = argv[1] if len(argv) > 1 else "certificate/certificate.json"
    with open(path, encoding="utf-8") as handle:
        record = json.load(handle)
    problems = check(record)
    if problems:
        print(f"{path}: {len(problems)} problem(s)")
        for problem in problems:
            print("  -", problem)
        return 1
    print(f"{path}: PASS - {record['title']} for {record['holder']}, "
          f"score {record['score']}, completed {record['completed_at']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
