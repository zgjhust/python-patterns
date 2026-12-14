#!/usr/bin/env python
# -*- coding: utf-8 -*-
import gc
import weakref

from patterns.structural.flyweight import Card, Card2


def test_card_reuses_instance_with_same_value_and_suit():
    c1 = Card('9', 'h')
    c2 = Card('9', 'h')
    assert c1 is c2
    assert c1.value == '9'
    assert c1.suit == 'h'


def test_card_creates_new_instance_for_different_arguments():
    c1 = Card('9', 'h')
    c2 = Card('9', 's')
    c3 = Card('10', 'h')
    assert c1 is not c2
    assert c1 is not c3
    assert c2 is not c3


def test_card_repr():
    assert repr(Card('9', 'h')) == '<Card: 9h>'


def test_card_pool_is_weak_and_entries_are_collected():
    card = Card('9', 'h')
    card.temp = None
    ref = weakref.ref(card)
    del card
    gc.collect()
    assert ref() is None
    assert not hasattr(Card('9', 'h'), 'temp')


def test_flyweight_meta_reuses_instances_with_same_arguments():
    cm1 = Card2('10', 'h', a=1)
    cm2 = Card2('10', 'h', a=1)
    cm3 = Card2('10', 'h', a=2)
    assert cm1 is cm2
    assert cm1 is not cm3


def test_flyweight_meta_pool_is_weak():
    cm = Card2('10', 'h', a=1)
    ref = weakref.ref(cm)
    pool = Card2.pool
    assert len(pool) >= 1
    del cm
    gc.collect()
    assert ref() is None
    assert len(pool) == 0


def test_flyweight_meta_keeps_subclasses_in_separate_instances():
    class SubCard(Card2):
        pass

    base = Card2('10', 'h', a=1)
    sub = SubCard('10', 'h', a=1)
    assert base is not sub
    assert isinstance(sub, SubCard)
    # Keep references alive until the end of the test.
    assert base is Card2('10', 'h', a=1)
