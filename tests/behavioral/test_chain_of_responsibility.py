#!/usr/bin/env python
# -*- coding: utf-8 -*-
from unittest.mock import MagicMock

import pytest

from patterns.behavioral.chain_of_responsibility import (
    ConcreteHandler0,
    ConcreteHandler1,
    ConcreteHandler2,
    FallbackHandler,
    Handler,
)


def build_chain():
    h0 = ConcreteHandler0()
    h1 = ConcreteHandler1()
    h2 = ConcreteHandler2(FallbackHandler())
    h0.successor = h1
    h1.successor = h2
    return h0


@pytest.mark.parametrize("value,expected", [
    (0, "request 0 handled in handler 0"),
    (9, "request 9 handled in handler 0"),
    (10, "request 10 handled in handler 1"),
    (19, "request 19 handled in handler 1"),
    (20, "request 20 handled in handler 2"),
    (29, "request 29 handled in handler 2"),
    (30, "end of chain, no handler for 30"),
    (-1, "end of chain, no handler for -1"),
])
def test_requests_are_routed_to_matching_handler(capsys, value, expected):
    build_chain().handle(value)
    assert capsys.readouterr().out.strip() == expected


def test_chain_demo_output(capsys):
    chain = build_chain()
    for request in [2, 5, 14, 22, 18, 3, 35, 27, 20]:
        chain.handle(request)
    assert capsys.readouterr().out.splitlines() == [
        "request 2 handled in handler 0",
        "request 5 handled in handler 0",
        "request 14 handled in handler 1",
        "request 22 handled in handler 2",
        "request 18 handled in handler 1",
        "request 3 handled in handler 0",
        "end of chain, no handler for 35",
        "request 27 handled in handler 2",
        "request 20 handled in handler 2",
    ]


def test_successful_handler_stops_the_chain(capsys):
    successor = MagicMock()
    h0 = ConcreteHandler0(successor)
    h0.handle(2)
    successor.handle.assert_not_called()
    assert capsys.readouterr().out.strip() == "request 2 handled in handler 0"


def test_unsuccessful_handler_without_successor_is_silent(capsys):
    ConcreteHandler0().handle(100)
    assert capsys.readouterr().out == ""


def test_fallback_handler_never_handles(capsys):
    assert FallbackHandler().check_range(99) is False
    assert capsys.readouterr().out.strip() == "end of chain, no handler for 99"


def test_handler_is_abstract():
    with pytest.raises(TypeError):
        Handler()
