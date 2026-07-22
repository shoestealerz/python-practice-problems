# 3. Dependency ordering

Implement `installation_order(packages)`.

`packages` maps a package name to a list of packages it depends on. Return a list containing every package exactly once, with each dependency appearing before the package that requires it. When multiple packages are available, choose the alphabetically earliest one so the result is deterministic.

Raise `ValueError` if a dependency is not present in the mapping or if the graph contains a cycle. Do not mutate the input. Practice graphs, sets, queues, and deterministic algorithms.

