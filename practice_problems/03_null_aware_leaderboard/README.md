# 3. Null-aware leaderboard pagination

Implement `leaderboard(players, page_size, cursor=None)`.

Return players ordered by score descending.  Players with `score=None` come after all scored players.  Break equal scores by `joined_at` ascending, then `username` ascending.  The returned `items` should preserve the original player dictionaries.

Requirements:

- Implement a stable composite ordering without multiplying values by `-1` (the data includes strings and nulls).
- Use an opaque keyset cursor based on the complete ordering tuple.
- Reject invalid page sizes and malformed cursors with `ValueError`.
- Do not mutate the input list.

