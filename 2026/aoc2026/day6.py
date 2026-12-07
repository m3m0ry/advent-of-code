from collections import defaultdict, deque
from dataclasses import dataclass
from enum import Enum
from itertools import product

from boiler import AbstractDay


class Direction(Enum):
    # Defined clockwise, values are (dx, dy) offsets
    UP = (-1, 0)
    RIGHT = (0, 1)
    DOWN = (1, 0)
    LEFT = (0, -1)

    def rotate(self):
        members = list(Direction)
        return members[(members.index(self) + 1) % len(members)]


@dataclass(frozen=True)
class Coord:
    x: int
    y: int

    def __add__(self, other):
        return Coord(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Coord(self.x - other.x, self.y - other.y)

    def move(self, d):
        return self + Coord(*d.value)


# Known positions of some nodes in the final layout
KNOWN = {'1': Coord(47, 30), '2': Coord(29, 59), '3': Coord(56, 35)}


class Day6(AbstractDay):
    def preprocess(self):
        graph = defaultdict(set)
        for line in self.puzzle:
            node, others = line.split('-')
            for other in others.split(','):
                graph[node].add(other)
                graph[other].add(node)
        self.connections = graph

    def distances(self, start):
        dist = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nb in self.connections[node]:
                if nb not in dist:
                    dist[nb] = dist[node] + 1
                    queue.append(nb)
        return dist

    def part1(self):
        graph = self.connections
        frontier = {k for k, v in graph.items() if len(v) == 2}
        visited = set(frontier)
        # Expand layer by layer until a single node is left
        while len(visited) < len(graph) - 1:
            frontier = {n for s in frontier for n in graph[s]} - visited
            visited |= frontier
        return (graph.keys() - visited).pop()

    def part2(self):
        current = [k for k, v in self.connections.items() if len(v) == 2][0]
        coordinates = {current: Coord(0, 0)}
        visited = {current}
        direction = Direction.RIGHT

        while len(visited) != len(self.connections):
            target = coordinates[current].move(direction)

            def wrong_place(k):
                # all visited neighbors of k must touch the square we step onto
                return any(abs(coordinates[v].x - target.x) + abs(coordinates[v].y - target.y) != 1
                           for v in self.connections[k] & visited)

            n = min([(k, len(self.connections[k] - visited)) for k in self.connections[current]-visited],
                    key=lambda x: wrong_place(x[0])*10000 + x[1]*100 + len(self.connections[x[0]]))
            visited.add(n[0])
            if n[1] == 1: # corner
                coordinates[n[0]] = target
                direction = direction.rotate()
            elif n[1] == 2:
                coordinates[n[0]] = target
            else:
                coordinates[n[0]] = target
                break
            current = n[0]

        x_size, y_size = (max(coordinates.values(), key=lambda x: x.x).x+1, max(coordinates.values(), key=lambda x: x.y).y+1)

        one = Coord(47,30)
        two = Coord(29,59)
        three = Coord(56,35)
        targets = {'1': one, '2': two, '3': three}

        def flip_x(coords, x_size):
            return {k: Coord(x_size - v.x - 1, v.y) for k, v in coords.items()}

        def flip_y(coords, y_size):
            return {k: Coord(v.x, y_size - v.y - 1) for k, v in coords.items()}

        def transpose(coords):
            return {k: Coord(v.y, v.x) for k, v in coords.items()}

        for swapped, fx, fy in product((False, True), repeat=3):
            c = transpose(coordinates) if swapped else coordinates
            if fx:
                c = flip_x(c, x_size)
            if fy:
                c = flip_y(c, y_size)
            diff = one - c['1']
            if all(c[k] + diff == pos for k, pos in targets.items()):
                res = c['2026'] + diff
                return f'{res.x},{res.y}'

        raise ValueError('No orientation matches the known landmarks')

