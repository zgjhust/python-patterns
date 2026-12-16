#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pytest

from patterns.structural.composite import CompositeGraphic, Ellipse, Graphic


def test_ellipse_render(capsys):
    Ellipse('1').render()
    assert capsys.readouterr().out.strip() == 'Ellipse: 1'


def test_graphic_render_is_abstract():
    with pytest.raises(NotImplementedError):
        Graphic().render()


def test_composite_renders_children_in_order(capsys):
    composite = CompositeGraphic()
    composite.add(Ellipse('a'))
    composite.add(Ellipse('b'))
    composite.render()
    assert capsys.readouterr().out.splitlines() == ['Ellipse: a', 'Ellipse: b']


def test_composite_renders_nested_composites(capsys):
    outer = CompositeGraphic()
    inner = CompositeGraphic()
    inner.add(Ellipse('1'))
    inner.add(Ellipse('2'))
    outer.add(inner)
    outer.add(Ellipse('3'))
    outer.render()
    assert capsys.readouterr().out.splitlines() == ['Ellipse: 1', 'Ellipse: 2', 'Ellipse: 3']


def test_remove_child(capsys):
    composite = CompositeGraphic()
    ellipse = Ellipse('1')
    composite.add(ellipse)
    composite.remove(ellipse)
    composite.render()
    assert capsys.readouterr().out == ''


def test_remove_missing_child_raises():
    with pytest.raises(ValueError):
        CompositeGraphic().remove(Ellipse('1'))
