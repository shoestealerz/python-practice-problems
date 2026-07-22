# 4. Time-window event pagination

Implement `events(records, start_time, end_time, page_size, cursor=None)`.

Return records whose `timestamp` is in the inclusive range `[start_time, end_time]`, ordered by `timestamp` descending and then `event_id` descending.  The cursor represents the last record returned and must continue from that exact position.

Requirements:

- Validate that `start_time <= end_time` and `page_size >= 1`.
- Handle multiple events with the same timestamp.
- Do not use list indexes or offsets in the cursor.
- A cursor from a different time window must be rejected.
- Return `next_cursor=None` when exhausted.

