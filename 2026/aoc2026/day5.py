from boiler import AbstractDay

from itertools import product
#[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
#[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
#[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
#[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
#[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
#[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.



def compute(number, op):
    match op[0]:
        case '*':
            return number * int(op[1])
        case '/':
            return number // int(op[1])
        case 'o':
            return int(str(oct(number))[2:])
        case 'b':
            return int(str(number)[0:-1]) if len(str(number)) > 1 else 0
        case _ if op[1:3] == '->':
            old = op[0]
            new = op[-1]
            return int(''.join(new if c == old else c for c in str(number)))
        case _:
            return int(str(number)+op)


def climb_the_tree(numbers, buttons):
    while True:
        new_numbers = set()
        for number in numbers:
            new_numbers.add(number)
            for button in buttons:
                new_number = compute(number, button)
                if len(str(new_number)) > 4:
                    continue
                if new_number in numbers:
                    continue
                new_numbers.add(new_number)
        if len(new_numbers) == len(numbers):
            return numbers
        numbers = new_numbers
        

class Day5(AbstractDay):
    def preprocess(self):
        buttons = self.puzzle[0]
        self.buttons = [b[:-2] for b in buttons[1:].split('[')]
        return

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
        numbers = set((0,))
        numbers = climb_the_tree(numbers, self.buttons)
        return sum(numbers)

