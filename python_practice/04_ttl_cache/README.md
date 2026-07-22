# 4. A tiny TTL cache

Implement `make_cache(ttl_seconds, clock)` in `solution.py`. It should return an object with `get(key, loader)` and `clear()` methods.

`loader` is a zero-argument callable used to produce a value on a cache miss. A cached value is valid while `current_time - stored_time < ttl_seconds`; expired entries should call the loader again. `clock()` returns the current numeric time. A loader exception must not leave a partially cached entry.

Raise `ValueError` for a non-positive TTL. Practice classes or closures, callable arguments, state, and exception safety.

