# 5. Search results with computed relevance

Implement `search_documents(documents, term, page_size, cursor=None)`.

Search case-insensitively for `term` in each document’s `title` and `body`.  Return only matching documents, ordered by:

1. number of occurrences in the title, descending;
2. number of occurrences in the body, descending;
3. `published_at`, descending;
4. `doc_id`, ascending.

Occurrences are non-overlapping, case-insensitive substring matches.  For example, `ha` occurs twice in `"haha"`.

Requirements:

- Store enough computed sort information in the cursor to continue correctly.
- Reject an empty term, invalid page sizes, malformed cursors, and cursors created for another term.
- Do not add computed fields to the returned document dictionaries.
- Do not mutate the input list.

