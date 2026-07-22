"""Drills 19–24: generators, laziness, and streaming transformations."""


def chunked(iterable, size):
    """Yield lists of at most size items; reject size < 1."""
    raise NotImplementedError


def pairwise(iterable):
    """Yield overlapping adjacent pairs without materializing the iterable."""
    raise NotImplementedError


def flatten_one_level(iterables):
    """Yield every item from each inner iterable in order."""
    raise NotImplementedError


def running_totals(numbers):
    """Yield the cumulative total after each input number."""
    raise NotImplementedError


def take_until(iterable, predicate):
    """Yield values up to but excluding the first value matching predicate."""
    raise NotImplementedError


def round_robin(left, right):
    """Alternate two iterables, then exhaust whichever remains."""
    raise NotImplementedError

