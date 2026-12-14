#!/usr/bin/env python
# -*- coding: utf-8 -*-
from unittest.mock import MagicMock

from patterns.structural.facade import (
    CPU,
    ComputerFacade,
    Memory,
    SolidStateDrive,
)


def test_cpu_prints_actions(capsys):
    cpu = CPU()
    cpu.freeze()
    cpu.jump('0x00')
    cpu.execute()
    assert capsys.readouterr().out.splitlines() == [
        'Freezing processor.',
        'Jumping to: 0x00',
        'Executing.',
    ]


def test_memory_load(capsys):
    Memory().load('0x00', 'data')
    assert capsys.readouterr().out.strip() == "Loading from 0x00 data: 'data'."


def test_solid_state_drive_read():
    assert SolidStateDrive().read('100', '1024') == 'Some data from sector 100 with size 1024'


def test_facade_start(capsys):
    ComputerFacade().start()
    assert capsys.readouterr().out.splitlines() == [
        'Freezing processor.',
        "Loading from 0x00 data: 'Some data from sector 100 with size 1024'.",
        'Jumping to: 0x00',
        'Executing.',
    ]


def test_facade_owns_parts_and_delegates_in_order():
    facade = ComputerFacade()
    assert isinstance(facade.cpu, CPU)
    assert isinstance(facade.memory, Memory)
    assert isinstance(facade.ssd, SolidStateDrive)

    calls = []
    facade.cpu = MagicMock()
    facade.cpu.freeze.side_effect = lambda: calls.append('freeze')
    facade.memory = MagicMock()
    facade.memory.load.side_effect = lambda *args: calls.append(('load', args))
    facade.cpu.jump.side_effect = lambda pos: calls.append(('jump', pos))
    facade.cpu.execute.side_effect = lambda: calls.append('execute')

    facade.start()
    assert calls == [
        'freeze',
        ('load', ('0x00', 'Some data from sector 100 with size 1024')),
        ('jump', '0x00'),
        'execute',
    ]
