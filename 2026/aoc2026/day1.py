from boiler import AbstractDay

from collections import Counter
from math import prod
from heapq import nsmallest

class Day1(AbstractDay):
    def preprocess(self):
        self.puzzle = [int(i) for i in self.puzzle]
        self.c = Counter(self.puzzle)
        return

    def part1(self):
        return prod(e for e, _ in self.c.most_common(3))

    def part2(self):
        return prod(nsmallest(3, self.c, key=self.c.get))

