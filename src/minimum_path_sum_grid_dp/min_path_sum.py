"""Finding the minimum-sum path from the top-left to the
bottom-right corner of a grid, moving only right or down at each
step, built from scratch via bottom-up dynamic programming - the
minimum cost to reach any cell is simply its own value plus
whichever of "arrive from above" or "arrive from the left" is
cheaper, since those are the only two ways to reach it."""

from __future__ import annotations

__all__ = ["min_path_sum", "MinPathSumError"]


class MinPathSumError(ValueError):
    """Raised when the grid is empty or has rows of unequal length."""


def min_path_sum(grid: list[list[int]]) -> int:
    """Returns the minimum possible sum of values along a path
    from the top-left cell of `grid` to the bottom-right cell,
    where each step may only move one cell right or one cell down.

    A DP table of the same shape as `grid` is built, where
    `table[row][col]` holds the minimum cost to reach that cell
    from the top-left corner. The first row and first column each
    have only one possible path (straight across or straight
    down), so their costs are simple running sums of the grid
    values along that edge. Every other cell's cost is its own
    grid value plus the cheaper of its two possible predecessors -
    the cell above it or the cell to its left - since those are
    the only two cells a path could have just come from to reach
    this one.
    """
    if not grid or not grid[0]:
        raise MinPathSumError("grid must be non-empty")

    num_rows, num_cols = len(grid), len(grid[0])
    if any(len(row) != num_cols for row in grid):
        raise MinPathSumError("every row must have the same length")

    table = [[0] * num_cols for _ in range(num_rows)]
    table[0][0] = grid[0][0]

    for col in range(1, num_cols):
        table[0][col] = table[0][col - 1] + grid[0][col]

    for row in range(1, num_rows):
        table[row][0] = table[row - 1][0] + grid[row][0]

    for row in range(1, num_rows):
        for col in range(1, num_cols):
            table[row][col] = grid[row][col] + min(
                table[row - 1][col], table[row][col - 1]
            )

    return table[num_rows - 1][num_cols - 1]
