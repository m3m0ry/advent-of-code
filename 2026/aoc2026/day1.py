from boiler import AbstractDay

from collections import Counter
from functools import reduce
import operator

class Day1(AbstractDay):
    def preprocess(self):
        self.c = Counter(self.puzzle)
        return

    def part1(self):
        return reduce(operator.mul, (int(e) for e, _ in self.c.most_common(3)))

    def part2(self):
        return reduce(operator.mul, (int(e) for e, _ in self.c.most_common()[-3:]))

