"""Drills 13–18: copying, aliasing, and preserving input values."""


def make_grid(rows, columns, fill=0):
    """Create independent rows; reject negative dimensions."""
    raise NotImplementedError


def append_history(history, event):
    """Return a new history with event appended; do not mutate history."""
    raise NotImplementedError


def update_profile(profile, changes):
    """Return a shallowly updated profile without mutating either mapping."""
    raise NotImplementedError


def deduplicate_by_id(records):
    """Keep the first record for each ID, preserving order and input objects."""
    raise NotImplementedError


def transpose(matrix):
    """Transpose a rectangular matrix; reject ragged rows with ValueError."""
    raise NotImplementedError


def partition(values, predicate):
    """Return (matching, nonmatching), preserving order and input."""
    raise NotImplementedError

