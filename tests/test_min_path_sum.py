import random

import pytest

from minimum_path_sum_grid_dp import MinPathSumError, min_path_sum


def _brute_force(grid):
    rows, cols = len(grid), len(grid[0])
    memo = {}

    def recurse(row, col):
        if (row, col) in memo:
            return memo[(row, col)]
        if row == rows - 1 and col == cols - 1:
            return grid[row][col]

        best = None
        if row + 1 < rows:
            best = recurse(row + 1, col)
        if col + 1 < cols:
            candidate = recurse(row, col + 1)
            if best is None or candidate < best:
                best = candidate

        result = grid[row][col] + best
        memo[(row, col)] = result
        return result

    return recurse(0, 0)


class TestMinPathSum:
    def test_a_classic_three_by_three_example(self):
        assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7

    def test_a_two_by_three_example(self):
        assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12

    def test_a_single_cell_grid(self):
        assert min_path_sum([[5]]) == 5

    def test_a_single_row(self):
        assert min_path_sum([[1, 2, 3]]) == 6

    def test_a_single_column(self):
        assert min_path_sum([[1], [2], [3]]) == 6

    def test_an_empty_grid_raises(self):
        with pytest.raises(MinPathSumError):
            min_path_sum([])

    def test_rows_of_unequal_length_raise(self):
        with pytest.raises(MinPathSumError):
            min_path_sum([[1, 2], [3]])


class TestRandomStressAgainstMemoizedRecursion:
    def test_many_random_grids_match_an_independent_recursive_reference(self):
        """The core correctness property: the bottom-up DP table
        must match an independent top-down memoized recursive
        reference (computing the minimum sum from each cell
        forward to the bottom-right corner), across many random
        grid shapes and values."""
        rng = random.Random(1)
        for _ in range(150):
            rows = rng.randint(1, 6)
            cols = rng.randint(1, 6)
            grid = [[rng.randint(0, 20) for _ in range(cols)] for _ in range(rows)]
            assert min_path_sum(grid) == _brute_force(grid)
