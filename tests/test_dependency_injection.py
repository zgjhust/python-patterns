#!/usr/bin/env python
# -*- coding: utf-8 -*-
import re

import pytest

from patterns.dependency_injection import (
    ConstructorInjection,
    ParameterInjection,
    SetterInjection,
    midnight_time_provider,
    production_code_time_provider,
)


def test_midnight_time_provider():
    assert midnight_time_provider() == '24:01'


def test_production_code_time_provider_format():
    value = production_code_time_provider()
    assert re.match(r'^\d{1,2}:\d{1,2}$', value)
    hour, minute = (int(part) for part in value.split(':'))
    assert 0 <= hour <= 23
    assert 0 <= minute <= 59


def test_constructor_injection():
    client = ConstructorInjection(midnight_time_provider)
    assert client.time_provider is midnight_time_provider
    assert client.get_current_time_as_html_fragment() == '<span class="tinyBoldText">24:01</span>'


def test_constructor_injection_accepts_any_provider():
    client = ConstructorInjection(lambda: 'stubbed')
    assert client.get_current_time_as_html_fragment() == '<span class="tinyBoldText">stubbed</span>'


def test_parameter_injection():
    client = ParameterInjection()
    assert client.get_current_time_as_html_fragment(lambda: 'stubbed') == (
        '<span class="tinyBoldText">stubbed</span>'
    )
    assert client.get_current_time_as_html_fragment(midnight_time_provider) == (
        '<span class="tinyBoldText">24:01</span>'
    )


def test_setter_injection_requires_provider():
    client = SetterInjection()
    with pytest.raises(AttributeError):
        client.get_current_time_as_html_fragment()


def test_setter_injection_uses_injected_provider():
    client = SetterInjection()
    client.set_time_provider(midnight_time_provider)
    assert client.time_provider is midnight_time_provider
    assert client.get_current_time_as_html_fragment() == '<span class="tinyBoldText">24:01</span>'
