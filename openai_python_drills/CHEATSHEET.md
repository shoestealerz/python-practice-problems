# Python pre-interview cheatsheet

## Know these without looking them up

```python
from collections import Counter, defaultdict, deque
import bisect
import heapq

counts = Counter(words)
groups = defaultdict(list)
queue = deque([start])

for index, value in enumerate(values):
    pass

for left, right in zip(a, b):
    pass

mapping = {item['id']: item for item in items}
positive_squares = [x * x for x in values if x > 0]
```

Dictionary and set lookup is average-case O(1). Their keys/elements must be hashable. Dictionaries preserve insertion order, but insertion order is not sorted order.

## Sorting

```python
ordered = sorted(
    records,
    key=lambda x: (-x['priority'], x['created_at'], x['id']),
)
```

- `sorted(values)` returns a new list.
- `values.sort()` mutates and returns `None`.
- Python's sort is stable.
- Tuples compare lexicographically.
- `reverse=True` reverses the entire key.
- Add a deterministic tiebreaker.
- Negation is useful for descending numbers, not arbitrary strings.

## Heaps

Python provides a min-heap:

```python
heapq.heappush(heap, (priority, item_id, item))
priority, item_id, item = heapq.heappop(heap)
```

If priorities tie, Python compares the next tuple value. Include a comparable tiebreaker so it never tries to compare dictionaries or custom objects.

## Mutability

Never use a mutable default:

```python
def collect(value, results=None):
    if results is None:
        results = []
```

Never build a matrix like this:

```python
grid = [[0] * columns] * rows  # rows alias one list
```

Use:

```python
grid = [[0] * columns for _ in range(rows)]
```

`list.copy()`, `dict.copy()`, and slicing are shallow copies. Nested values remain shared.

## Equality and missing values

```python
if value is None:       # identity / missing sentinel
    pass

if left == right:       # value equality
    pass
```

Avoid `supplied or default` when `0`, `False`, `''`, or `[]` are valid values. Use an explicit `is None` check.

## Functions and exceptions

```python
def function(required, optional=None, *, keyword_only=False):
    pass

try:
    result = parse(value)
except (TypeError, ValueError) as exc:
    raise ValueError('invalid input') from exc
```

Validate at public boundaries. Catch specific exceptions. Do not silently swallow failures.

## Iterators

Generator expressions and `map`/`filter` are lazy and generally single-use:

```python
squares = (x * x for x in values)

def batches(values, size):
    for start in range(0, len(values), size):
        yield values[start:start + size]
```

## Common gotchas

- Slice and `range` upper bounds are excluded.
- Do not mutate a collection while iterating over it unless the behavior is deliberate.
- `set.remove` raises when absent; `set.discard` does not.
- `dict.get(key)` cannot distinguish a missing key from a stored `None` without a sentinel.
- `and` and `or` return operands, not necessarily booleans.
- `bool` is a subclass of `int`.
- `float('nan') != float('nan')`.
- `//` floors, including for negative numbers.
- Deep recursion can hit Python's recursion limit.
- Base64 APIs return bytes; JSON APIs only support serializable values.
- Naive and timezone-aware datetimes cannot be compared.
- `async def` produces a coroutine until awaited; async does not accelerate CPU-bound work.

## Interview execution checklist

1. Restate the contract.
2. Clarify malformed input, duplicates, ties, and empty input.
3. Start with the simplest correct design.
4. Use small helpers and descriptive names.
5. Test ordinary, boundary, and malformed cases.
6. State time and space complexity.
7. Incorporate interviewer feedback visibly.

