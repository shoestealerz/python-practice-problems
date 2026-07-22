# 2. Inventory reconciliation

Implement `reconcile(initial, transactions)`.

`initial` maps product names to starting quantities. Each transaction is a dictionary with `product`, `operation` (`'receive'` or `'ship'`), and positive integer `quantity`.

Apply transactions in order and return a new dictionary containing every product with its final quantity. Raise `ValueError` if an operation is unknown, a quantity is invalid, a product would become negative, or a transaction is missing a required field. Do not mutate `initial`.

Return products in alphabetical order when iterated. Practice `dict`, exceptions, validation, and aggregation.

