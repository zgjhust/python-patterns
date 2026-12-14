#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Graph search algorithms (non-Gang-of-Four pattern).

A GraphSearch object wraps an adjacency-list graph and provides depth-first
search helpers to find a path, all simple paths, or the shortest path between
two nodes. This is an algorithmic idiom rather than a classic design pattern.

*References:
https://www.python.org/doc/essays/graphs/

*TL;DR80
Graph traversal algorithms: find a path, all paths, or the shortest path.

*Examples in Python ecosystem:
- NetworkX shortest path algorithms: https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html
"""


class GraphSearch:

    """Graph search emulation in python, from source
    http://www.python.org/doc/essays/graphs/"""

    def __init__(self, graph):
        self.graph = graph

    def find_path(self, start, end, path=None):
        path = path or []

        path.append(start)
        if start == end:
            return path
        for node in self.graph.get(start, []):
            if node not in path:
                newpath = self.find_path(node, end, path[:])
                if newpath:
                    return newpath

    def find_all_path(self, start, end, path=None):
        path = path or []
        path.append(start)
        if start == end:
            return [path]
        paths = []
        for node in self.graph.get(start, []):
            if node not in path:
                newpaths = self.find_all_path(node, end, path[:])
                paths.extend(newpaths)
        return paths

    def find_shortest_path(self, start, end, path=None):
        path = path or []
        path.append(start)

        if start == end:
            return path
        shortest = None
        for node in self.graph.get(start, []):
            if node not in path:
                newpath = self.find_shortest_path(node, end, path[:])
                if newpath:
                    if not shortest or len(newpath) < len(shortest):
                        shortest = newpath
        return shortest


def main():
    # example of graph usage
    graph = {'A': ['B', 'C'], 'B': ['C', 'D'], 'C': ['D'], 'D': ['C'], 'E': ['F'], 'F': ['C']}

    # initialization of new graph search object
    graph1 = GraphSearch(graph)

    print(graph1.find_path('A', 'D'))
    print(graph1.find_all_path('A', 'D'))
    print(graph1.find_shortest_path('A', 'D'))


if __name__ == '__main__':
    main()


OUTPUT = """
['A', 'B', 'C', 'D']
[['A', 'B', 'C', 'D'], ['A', 'B', 'D'], ['A', 'C', 'D']]
['A', 'B', 'D']
"""  # noqa
