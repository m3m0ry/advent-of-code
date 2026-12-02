from boiler import AbstractDay

import queue
from collections import defaultdict

def dag_paths(init, graph, goal, goal_seen):
    q = queue.Queue()
    q.put(init)
    paths = 0
    while not q.empty():
        node = q.get()
        if node == goal:
            paths += 1
        if node not in graph:
            continue
        if node in goal_seen:
            continue
        for next_node in graph[node]:
            q.put(next_node)
    return paths


def reverse_graph(graph):
    g = graph
    n = defaultdict(list)
    for k, vals in g.items():
        for v in vals:
            n[v].append(k)
    return n


def accessible_from(init, graph):
    q = queue.Queue()
    q.put(init)
    seen = {init}
    while not q.empty():
        node = q.get()
        if node not in graph:
            continue
        for next_node in graph[node]:
            if next_node not in seen:
                q.put(next_node)
                seen.add(next_node)
    return seen


def traverse(init, graph, goal):
    q = queue.Queue()
    cost = defaultdict(lambda: 0)
    cost[init] = 1
    q.put(init)
    seen = {init}
    while not q.empty():
        node = q.get()
        if node not in graph:
            continue
        for next_node in graph[node]:
            cost[next_node] += 1
            if next_node not in seen:
                q.put(next_node)
                seen.add(next_node)

    for k, v in cost.items():
        print(k, v)


    paths = defaultdict(lambda: 1)
    q.put(init)
    seen = {init}
    while not q.empty():
        node = q.get()
        c = cost[node]
        if node == goal:
            continue
        if node not in graph:
            continue
        for next_node in graph[node]:
            paths[next_node] *= c
            if next_node not in seen:
                q.put(next_node)
                seen.add(next_node)

    return paths


class Day11(AbstractDay):
    def preprocess(self):
        graph = defaultdict(list)
        for l in self.puzzle:
            i, o = l.split(':')
            o = o.split()
            graph[i] = o

        self.graph = graph
        return

    def part1(self):
        g = self.graph
        out_seen = accessible_from('out', g)
        return dag_paths('you', g, 'out', out_seen)

    def part2(self):
        g = self.graph
        fft_seen = accessible_from('fft', g)
        dac_seen = accessible_from('dac', g)
        out_seen = accessible_from('out', g)
        fft_b4_dac = 'dac' in fft_seen

        print(traverse('svr', g, 'fft'))

        #two = dag_paths('fft', g, 'dac', dac_seen)
        #print(two)

        return None

