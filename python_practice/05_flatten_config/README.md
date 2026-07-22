# 5. Flatten nested configuration

Implement `flatten_config(config)`.

Convert a nested configuration dictionary into a flat dictionary whose keys use dot notation. For example:

```python
flatten_config({'db': {'host': 'localhost', 'ports': [5432, 5433]}})
# {'db.host': 'localhost', 'db.ports': [5432, 5433]}
```

Only dictionaries are flattened; lists, tuples, strings, numbers, booleans, and `None` are leaf values. An empty dictionary is also a leaf and should be retained. Raise `ValueError` if any key is not a non-empty string or if a flattened key would collide with another key. Do not mutate the input.

Practice recursion, type checks, copying references safely, and handling edge cases.

