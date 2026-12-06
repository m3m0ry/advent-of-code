from boiler import AbstractDay

from itertools import product



def compute(number, op):
    match op[0]:
        case '*':
            return number * int(op[1:])
        case '/':
            return number // int(op[1:])
        case 'o':
            return int(f"{number:o}")      # octal digits read as a decimal number
        case 'b':
            return number // 10            # drop the last digit (0 stays 0)
        case _ if op[1:3] == '->':
            return int(str(number).replace(op[0], op[-1]))
        case _:
            return int(f"{number}{op}")    # append digit(s)


def climb_the_tree(numbers, buttons, max_digits=4):
    seen = set(numbers)
    stack = list(numbers)
    while stack:
        number = stack.pop()
        for button in buttons:
            new = compute(number, button)
            if len(str(new)) <= max_digits and new not in seen:
                seen.add(new)
                stack.append(new)
    return seen        


class Day5(AbstractDay):
    def preprocess(self):
        self.buttons = [b[:-2] for b in self.puzzle[0][1:].split('[')]

    def part1(self):
        numbers = set((0,))
        for i in range(1, 4):
            for perm in product(self.buttons, repeat=i):
                number = 0
                for p in perm:
                    number = compute(number, p)
                numbers.add(number)
        return sum(numbers)

    def part2(self):
        return sum(climb_the_tree({0}, self.buttons))

