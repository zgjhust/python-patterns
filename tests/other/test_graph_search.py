#!/usr/bin/env python
# -*- coding: utf-8 -*-
from patterns.other.graph_search import GraphSearch

GRAPH = {
    'A': ['B', 'C'],
    'B': ['C', 'D'],
    'C': ['D'],
    'D': ['C'],
    'E': ['F'],
    'F': ['C'],
}


def test_find_path():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_path('A', 'D') == ['A', 'B', 'C', 'D']


def test_find_path_through_intermediate_node():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_path('A', 'C') == ['A', 'B', 'C']


def test_find_path_to_self():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_path('A', 'A') == ['A']


def test_find_path_returns_none_when_unreachable():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_path('A', 'F') is None
    assert searcher.find_path('Z', 'A') is None


def test_find_all_paths():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_all_path('A', 'D') == [
        ['A', 'B', 'C', 'D'],
        ['A', 'B', 'D'],
        ['A', 'C', 'D'],
    ]


def test_find_all_paths_returns_empty_list_when_unreachable():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_all_path('A', 'F') == []


def test_find_all_paths_to_self():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_all_path('A', 'A') == [['A']]


def test_find_shortest_path():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_shortest_path('A', 'D') == ['A', 'B', 'D']


def test_find_shortest_path_to_self():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_shortest_path('A', 'A') == ['A']


def test_find_shortest_path_returns_none_when_unreachable():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_shortest_path('A', 'F') is None


def test_repeated_calls_do_not_share_path_state():
    searcher = GraphSearch(GRAPH)
    assert searcher.find_path('A', 'D') == ['A', 'B', 'C', 'D']
    assert searcher.find_path('A', 'D') == ['A', 'B', 'C', 'D']


def test_empty_graph():
    searcher = GraphSearch({})
    assert searcher.find_path('A', 'B') is None
    assert searcher.find_all_path('A', 'B') == []
    assert searcher.find_shortest_path('A', 'B') is None
