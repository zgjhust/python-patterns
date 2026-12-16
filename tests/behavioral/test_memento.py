#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pytest

from patterns.behavioral.memento import NumObj, Transaction, Transactional, memento


class Nested:
    def __init__(self):
        self.data = {'items': [1, 2, 3]}


def test_memento_restores_shallow_state():
    obj = NumObj(1)
    restore = memento(obj)
    obj.value = 2
    obj.extra = 'added'
    restore()
    assert obj.value == 1
    assert not hasattr(obj, 'extra')


def test_shallow_memento_does_not_copy_nested_mutable_objects():
    obj = Nested()
    restore = memento(obj)
    obj.data['items'].append(4)
    restore()
    assert obj.data['items'] == [1, 2, 3, 4]


def test_deep_memento_restores_nested_mutable_objects():
    obj = Nested()
    restore = memento(obj, deep=True)
    obj.data['items'].append(4)
    obj.data['items'].clear()
    restore()
    assert obj.data['items'] == [1, 2, 3]


def test_transaction_commit_and_rollback_restore_multiple_targets():
    first = NumObj(1)
    second = NumObj(10)
    transaction = Transaction(True, first, second)

    first.increment()
    second.increment()
    assert (first.value, second.value) == (2, 11)
    transaction.rollback()
    assert (first.value, second.value) == (1, 10)

    first.value = 5
    transaction.commit()
    first.value = 6
    transaction.rollback()
    assert first.value == 5


def test_numobj_do_stuff_rolls_back_on_failure():
    num_obj = NumObj(2)
    with pytest.raises(TypeError):
        num_obj.do_stuff()
    assert num_obj.value == 2


def test_transactional_keeps_changes_when_method_succeeds():
    class Counter:
        def __init__(self):
            self.value = 0

        @Transactional
        def add(self, amount):
            self.value += amount
            return self.value

        @Transactional
        def add_then_fail(self, amount):
            self.value += amount
            raise RuntimeError('boom')

    counter = Counter()
    assert counter.add(2) == 2
    assert counter.value == 2

    with pytest.raises(RuntimeError):
        counter.add_then_fail(5)
    assert counter.value == 2
