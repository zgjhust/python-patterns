#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pytest

from patterns.other.blackboard import (
    AbstractExpert,
    Blackboard,
    Controller,
    Professor,
    Scientist,
    Student,
)


def test_blackboard_initial_state():
    blackboard = Blackboard()
    assert blackboard.experts == []
    assert blackboard.common_state == {
        'problems': 0,
        'suggestions': 0,
        'contributions': [],
        'progress': 0,
    }


def test_add_expert():
    blackboard = Blackboard()
    expert = Student(blackboard)
    blackboard.add_expert(expert)
    assert blackboard.experts == [expert]


def test_abstract_expert_cannot_be_instantiated():
    with pytest.raises(TypeError):
        AbstractExpert(Blackboard())


def test_student_contributes(monkeypatch):
    blackboard = Blackboard()
    student = Student(blackboard)
    assert student.is_eager_to_contribute is True

    monkeypatch.setattr('patterns.other.blackboard.random.randint', lambda low, high: low)
    student.contribute()

    state = blackboard.common_state
    assert state['problems'] == 1
    assert state['suggestions'] == 1
    assert state['contributions'] == ['Student']
    assert state['progress'] == 1


def test_scientist_eagerness_depends_on_random(monkeypatch):
    blackboard = Blackboard()
    scientist = Scientist(blackboard)

    monkeypatch.setattr('patterns.other.blackboard.random.randint', lambda low, high: 0)
    assert not scientist.is_eager_to_contribute

    monkeypatch.setattr('patterns.other.blackboard.random.randint', lambda low, high: 1)
    assert scientist.is_eager_to_contribute


def test_scientist_contributes(monkeypatch):
    blackboard = Blackboard()
    scientist = Scientist(blackboard)

    monkeypatch.setattr('patterns.other.blackboard.random.randint', lambda low, high: high)
    scientist.contribute()

    state = blackboard.common_state
    assert state['problems'] == 20
    assert state['suggestions'] == 20
    assert state['contributions'] == ['Scientist']
    assert state['progress'] == 30


def test_professor_eagerness_depends_on_problems():
    blackboard = Blackboard()
    professor = Professor(blackboard)

    blackboard.common_state['problems'] = 100
    assert not professor.is_eager_to_contribute

    blackboard.common_state['problems'] = 101
    assert professor.is_eager_to_contribute


def test_professor_contributes(monkeypatch):
    blackboard = Blackboard()
    professor = Professor(blackboard)

    monkeypatch.setattr('patterns.other.blackboard.random.randint', lambda low, high: low)
    professor.contribute()

    state = blackboard.common_state
    assert state['problems'] == 1
    assert state['suggestions'] == 10
    assert state['contributions'] == ['Professor']
    assert state['progress'] == 10


def test_controller_run_loop_stops_when_progress_reaches_100():
    blackboard = Blackboard()

    class FixedExpert(AbstractExpert):
        def __init__(self, board, eager, name):
            super().__init__(board)
            self.eager = eager
            self.name = name

        @property
        def is_eager_to_contribute(self):
            return self.eager

        def contribute(self):
            self.blackboard.common_state['contributions'].append(self.name)
            self.blackboard.common_state['progress'] += 50

    blackboard.add_expert(FixedExpert(blackboard, True, 'eager'))
    blackboard.add_expert(FixedExpert(blackboard, False, 'lazy'))

    contributions = Controller(blackboard).run_loop()
    assert contributions == ['eager', 'eager']
    assert blackboard.common_state['progress'] == 100


def test_controller_run_loop_with_real_experts():
    blackboard = Blackboard()
    blackboard.add_expert(Student(blackboard))
    blackboard.add_expert(Scientist(blackboard))
    blackboard.add_expert(Professor(blackboard))

    contributions = Controller(blackboard).run_loop()
    assert blackboard.common_state['progress'] >= 100
    assert contributions
    assert set(contributions) <= {'Student', 'Scientist', 'Professor'}


def test_controller_returns_empty_contributions_when_done():
    blackboard = Blackboard()
    blackboard.common_state['progress'] = 100
    assert Controller(blackboard).run_loop() == []
