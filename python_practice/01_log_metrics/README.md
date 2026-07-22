# 1. Log metrics

Implement `summarize_logs(lines)` in `solution.py`.

Each line has the format `timestamp|level|service|message`, where `timestamp` is ISO-8601 UTC, `level` is `INFO`, `WARN`, or `ERROR`, and `message` may contain spaces. Ignore blank lines. Raise `ValueError` for malformed lines, invalid timestamps, or unknown levels.

Return:

```python
{
    'total': 4,
    'by_level': {'INFO': 2, 'WARN': 1, 'ERROR': 1},
    'by_service': {'api': 3, 'worker': 1},
    'errors': ['database unavailable'],
}
```

`errors` should contain error messages in input order. Use the standard library only.

