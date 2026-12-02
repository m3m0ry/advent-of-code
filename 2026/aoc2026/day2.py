from boiler import AbstractDay

from itertools import cycle, pairwise
from more_itertools import before_and_after


class Day2(AbstractDay):
    def preprocess(self):
        return

    def part1(self):
        program = self.puzzle[0]
        pos = "roygbv".index
        return sum((pos(b) - pos(a) - 1) % 6 + 1 for a, b in pairwise("r" + program))

    def part2(self):
        program = self.puzzle[0]
        pos = {c: i for i, c in enumerate('roygbv')}
        last = max(program, key='rvbgyo'.index)
        return 6 * len(program) - (-pos[last]) % 6
