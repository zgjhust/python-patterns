#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pytest

from patterns.fundamental.delegation_pattern import Delegate, Delegator


def test_delegator_exposes_delegate_attributes():
    delegate = Delegate()
    delegator = Delegator(delegate)
    assert delegator.delegate is delegate
    assert delegator.p1 == 123


def test_delegator_forwards_method_calls():
    delegator = Delegator(Delegate())
    assert delegator.do_something('nothing') == 'Doing nothing'
    assert delegator.do_something(something='something') == 'Doing something'


def test_delegator_forwards_arguments_and_kwargs():
    class Calculator:
        def add(self, a, b=0):
            return a + b

    delegator = Delegator(Calculator())
    assert delegator.add(1, b=2) == 3


def test_delegator_raises_for_missing_attributes():
    delegator = Delegator(Delegate())
    with pytest.raises(AttributeError):
        delegator.p2
    with pytest.raises(AttributeError):
        delegator.do_anything()


def test_delegator_returns_callables_as_wrappers():
    delegator = Delegator(Delegate())
    assert callable(delegator.do_something)
    assert not callable(delegator.p1)


def test_delegate_defaults():
    delegate = Delegate()
    assert delegate.p1 == 123
    assert delegate.do_something('x') == 'Doing x'
