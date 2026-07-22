# OpenAI Python interview drills

This track builds the Python reflexes that should feel automatic before tackling larger coding problems. [OpenAI's public interview guide](https://openai.com/interview-guide/) emphasizes well-designed solutions, high-quality code, performance, tests, communication, and collaboration; it does not publish a fixed syntax checklist or question bank.

Read [`CHEATSHEET.md`](CHEATSHEET.md), then solve the drills in order. Each function is deliberately small enough to finish in roughly 5–15 minutes.

## Running tests

Run one group while working:

```bash
python -m unittest openai_python_drills.tests.test_collections
```

Run everything:

```bash
python -m unittest discover -s openai_python_drills -p 'test_*.py'
```

The starter tests initially fail with `NotImplementedError`. Add more tests whenever you discover an edge case.

## Recommended order

1. `collections.py` — dictionaries, sets, counters, queues
2. `sorting.py` — stable sorting, heaps, intervals, binary search
3. `mutability.py` — copying, aliasing, input preservation
4. `iterators.py` — generators, laziness, batching
5. `robust_code.py` — validation, exceptions, falsy values, serialization

For every drill, say out loud:

1. What is the input/output contract?
2. What are the empty and malformed cases?
3. What is the time and space complexity?
4. What tests prove that the implementation is correct?

Use [`PROGRESS.md`](PROGRESS.md) to track which drills you can solve without documentation.

