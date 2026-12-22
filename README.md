# minimum-path-sum-grid-dp

Finding the minimum-sum path from the top-left to the
bottom-right corner of a grid, moving only right or down at each
step, built entirely from scratch via bottom-up dynamic
programming.

## Decisions worth knowing

- **A DP table of the same shape as the grid holds, for each
  cell, the minimum cost to reach it from the top-left corner** -
  built up from the top-left outward, so that by the time any
  cell's cost is computed, both of its possible predecessors
  (above and to the left) have already been finalized.
- **The first row and first column are filled separately as
  simple running sums** - since each of those edge cells has only
  one possible path leading into it (straight across, or straight
  down), there is no "cheaper of two options" choice to make for
  them at all.
- **Every other cell's cost is its own grid value plus the
  cheaper of its two possible predecessors** - the cell above it
  or the cell to its left - since a path moving only right or down
  could only just have come from one of those two cells to arrive
  here.

## Usage

```python
from minimum_path_sum_grid_dp import min_path_sum

min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]])  # 7  (1->3->1->1->1)
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a warehouse-delivery-
robot routing scenario, degenerate shapes (a single cell, a
single row, a single column), malformed-grid error cases, and 150
random grid shapes and values matched against an independent
top-down memoized recursive reference.

- `test_many_random_grids_match_an_independent_recursive_reference`
  is the strongest available correctness check - confirming the
  bottom-up DP table agrees with an independent memoized recursive
  computation of the same minimum, across many random grid shapes
  and values.

## Known limitations

- The grid must be non-empty and rectangular (every row the same
  length); `MinPathSumError` is raised otherwise.
- Only supports moving right or down; the related problem variant
  allowing up/left/diagonal movement (which can introduce cycles
  and requires a different algorithm, such as Dijkstra's) is not
  implemented here.
