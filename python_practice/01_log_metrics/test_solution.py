import unittest
from .solution import summarize_logs


class TestLogMetrics(unittest.TestCase):
    def test_summary(self):
        lines = [
            '2026-01-01T10:00:00Z|INFO|api|started',
            '2026-01-01T10:01:00Z|ERROR|api|database unavailable',
            '',
            '2026-01-01T10:02:00Z|WARN|worker|slow job',
            '2026-01-01T10:03:00Z|INFO|api|finished',
        ]
        self.assertEqual(summarize_logs(lines), {
            'total': 4,
            'by_level': {'INFO': 2, 'WARN': 1, 'ERROR': 1},
            'by_service': {'api': 3, 'worker': 1},
            'errors': ['database unavailable'],
        })

    def test_invalid_line(self):
        with self.assertRaises(ValueError):
            summarize_logs(['not a log'])


if __name__ == '__main__':
    unittest.main()
