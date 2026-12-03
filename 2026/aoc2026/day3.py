from boiler import AbstractDay

import numpy as np

from itertools import combinations

class Day3(AbstractDay):
    def preprocess(self):
        self.puzzle = np.array([[i for i in l] for l in self.puzzle])
        return

    def part1(self):
        grid = self.puzzle == '#'
        n_rows = grid.shape[0]
        total = 0
        for r, row in enumerate(grid):
            for i, j in combinations(np.flatnonzero(row), 2):
                r2 = r + j - i  # row of the square's bottom edge
                if r2 < n_rows and grid[r2, i] and grid[r2, j]:
                    total += 1
        return total

    def part2(self):
        grid = self.puzzle == '#'
        n_rows, n_cols = grid.shape
        total = 0
        raute_i, raute_j = np.nonzero(grid)

        for i, j in zip(raute_i, raute_j):
            for k, l in zip(raute_i, raute_j):
                if i <= k and j < l:
                    diff_x = k - i
                    diff_y = l - j

                    a, b = i + diff_y, j - diff_x
                    c, d = k + diff_y, l - diff_x

                    if not (0 <= a < n_rows and 0 <= b < n_cols):
                        continue
                    if not (0 <= c < n_rows and 0 <= d < n_cols):
                        continue

                    if grid[a, b] and grid[c, d]:
                        total += 1

        return total

