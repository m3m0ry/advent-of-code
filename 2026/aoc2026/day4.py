from boiler import AbstractDay

def consistent(seq):
    return len(set(seq) - {'?'}) <= 1


def min_instructions(barcode):
    return next(
        i for i in range(1, len(barcode) + 1)
        if all(consistent(barcode[j::i]) for j in range(i))
    )


class Day4(AbstractDay):
    def preprocess(self):
        return

    def part1(self):
        return sum(min_instructions(b) for b in self.puzzle)

    def part2(self):
        p = ''.join(self.puzzle)
        return min_instructions(p)
