import unittest
from unittest.mock import Mock

from server import Handler


class ServiceTests(unittest.TestCase):
    def route(self, path):
        # Invoke the handler without opening a local listening socket. This keeps
        # the unit tests usable in restricted environments as well as locally.
        handler = object.__new__(Handler)
        handler.path = path
        handler._send_json = Mock()
        Handler.do_GET(handler)
        return handler._send_json.call_args.args

    def test_health_reports_ok(self):
        status, payload = self.route("/health")
        self.assertEqual(status, 200)
        self.assertEqual(payload["status"], "ok")
        self.assertGreaterEqual(payload["uptime_seconds"], 0)

    def test_hello_and_unknown_route(self):
        status, payload = self.route("/hello")
        self.assertEqual(status, 200)
        self.assertIn("Hello", payload["message"])
        status, payload = self.route("/missing")
        self.assertEqual(status, 404)
        self.assertEqual(payload["error"], "not found")


if __name__ == "__main__":
    unittest.main()
