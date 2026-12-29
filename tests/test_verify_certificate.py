import copy
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import verify_certificate  # noqa: E402

GOOD = {
    "certificate_id": "03f67c698eb8",
    "url": "https://www.hackerrank.com/certificates/03f67c698eb8",
    "issuer": "HackerRank",
    "title": "SQL (Basic) Certificate",
    "skill": "sql_basic",
    "holder": "Youssef Ahmed",
    "status": "earned",
    "score": 100,
    "completed_at": "2026-12-29",
    "source": "the certificate page, read on 29 December 2026",
}
NOW = datetime(2026, 12, 30, tzinfo=timezone.utc)


class CertificateTest(unittest.TestCase):
    def test_the_shipped_record_passes(self):
        self.assertEqual(verify_certificate.check(GOOD, NOW), [])

    def test_missing_field_is_reported(self):
        record = copy.deepcopy(GOOD)
        del record["score"]
        self.assertIn("missing field: score", verify_certificate.check(record, NOW))

    def test_url_that_does_not_carry_the_id_is_reported(self):
        record = dict(GOOD, url="https://www.hackerrank.com/certificates/aaaaaaaaaaaa")
        problems = verify_certificate.check(record, NOW)
        self.assertTrue(any("the url carries aaaaaaaaaaaa" in p for p in problems), problems)

    def test_short_id_is_reported(self):
        record = dict(GOOD, certificate_id="03f67c", url="https://www.hackerrank.com/certificates/03f67c")
        problems = verify_certificate.check(record, NOW)
        self.assertTrue(any("12 lowercase hex" in p for p in problems), problems)

    def test_status_other_than_earned_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, status="in_progress"), NOW)
        self.assertTrue(any("not an earned certificate" in p for p in problems), problems)

    def test_score_outside_percentage_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, score=140), NOW)
        self.assertTrue(any("not an integer percentage" in p for p in problems), problems)

    def test_future_date_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, completed_at="2027-01-01T00:00:00Z"), NOW)
        self.assertTrue(any("in the future" in p for p in problems), problems)

    def test_bad_timestamp_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, completed_at="29/12/2026"), NOW)
        self.assertTrue(any("not an ISO date or timestamp" in p for p in problems), problems)

    def test_empty_holder_is_reported(self):
        problems = verify_certificate.check(dict(GOOD, holder="  "), NOW)
        self.assertTrue(any("holder is empty" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
