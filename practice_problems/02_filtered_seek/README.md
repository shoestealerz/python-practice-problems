# 2. Filtered seek pagination

Implement `search(items, category=None, min_price=None, sort=None, page_size=10, cursor=None)`.

Filter the records first.  `category` matches exactly, and `min_price` is inclusive.  The default sort is `price` ascending, then `id` ascending.  A custom sort has the same `(field, direction)` format as problem 1.

Requirements:

- The cursor must encode enough information to reject reuse with a different filter or sort specification.
- Use keyset pagination, never page-number offsets.
- Include `id` ascending as a tiebreaker unless it is already present.
- Do not mutate `items`.
- Raise `ValueError` for invalid arguments or a cursor that does not match the query.

