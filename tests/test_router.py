import unittest
from router import parse_time, summarize


class RouterTests(unittest.TestCase):
    def test_groups_and_escalates_customer_facing_alerts(self):
        incidents = summarize([
            {"timestamp":"2026-08-06T12:01:00Z", "service":"api", "priority":"critical", "customer_impact":True},
            {"timestamp":"2026-08-06T12:05:00Z", "service":"api", "priority":"high", "customer_impact":False},
        ])
        self.assertEqual(incidents[0]["severity"], "SEV-1")
        self.assertEqual(incidents[0]["alert_count"], 2)

    def test_rejects_timestamp_without_timezone(self):
        with self.assertRaisesRegex(ValueError, "timezone"):
            parse_time("2026-08-06T12:01:00")

    def test_rejects_alert_without_service(self):
        with self.assertRaisesRegex(ValueError, "service is required"):
            summarize([{"timestamp": "2026-08-06T12:01:00Z"}])

    def test_rejects_unknown_alert_priority(self):
        with self.assertRaisesRegex(ValueError, "priority is invalid"):
            summarize([{"timestamp": "2026-08-06T12:01:00Z", "service": "api", "priority": "urgent"}])

    def test_accepts_case_insensitive_alert_priorities(self):
        incidents = summarize([{"timestamp": "2026-08-06T12:01:00Z", "service": "api", "priority": "CRITICAL"}])
        self.assertEqual(incidents[0]["severity"], "SEV-2")


if __name__ == "__main__":
    unittest.main()
