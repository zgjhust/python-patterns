#!/usr/bin/env python
# -*- coding: utf-8 -*-
from patterns.behavioral.template import (
    convert_to_text,
    get_csv,
    get_pdf,
    get_text,
    saver,
    template_function,
)


def test_getters():
    assert get_text() == 'plain-text'
    assert get_pdf() == 'pdf'
    assert get_csv() == 'csv'


def test_template_saves_without_conversion(capsys):
    template_function(get_text, to_save=True)
    assert capsys.readouterr().out.splitlines() == [
        'Got `plain-text`',
        'Skip conversion',
        '[SAVE]',
        '`plain-text` was processed',
    ]


def test_template_converts_short_data(capsys):
    template_function(get_pdf, converter=convert_to_text)
    assert capsys.readouterr().out.splitlines() == [
        'Got `pdf`',
        '[CONVERT]',
        '`pdf as text` was processed',
    ]


def test_converter_is_not_called_for_long_data(capsys):
    def fail_converter(data):
        raise AssertionError('should not be called')

    template_function(get_text, converter=fail_converter)
    assert 'Skip conversion' in capsys.readouterr().out


def test_converter_is_not_called_when_not_provided(capsys):
    template_function(get_pdf)
    assert capsys.readouterr().out.splitlines() == [
        'Got `pdf`',
        'Skip conversion',
        '`pdf` was processed',
    ]


def test_saver_output(capsys):
    saver()
    assert capsys.readouterr().out.strip() == '[SAVE]'
