#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pytest

from patterns.behavioral.registry import BaseRegisteredClass, RegistryHolder


@pytest.fixture(autouse=True)
def restore_registry():
    original = dict(RegistryHolder.REGISTRY)
    try:
        yield
    finally:
        RegistryHolder.REGISTRY.clear()
        RegistryHolder.REGISTRY.update(original)


def test_base_class_is_registered():
    assert RegistryHolder.REGISTRY['BaseRegisteredClass'] is BaseRegisteredClass


def test_subclasses_are_registered_by_name():
    class Alpha(BaseRegisteredClass):
        pass

    class Beta(Alpha):
        pass

    assert RegistryHolder.REGISTRY['Alpha'] is Alpha
    assert RegistryHolder.REGISTRY['Beta'] is Beta


def test_get_registry_returns_a_copy():
    registry = RegistryHolder.get_registry()
    registry['Injected'] = object
    assert 'Injected' not in RegistryHolder.REGISTRY
    assert RegistryHolder.get_registry() == RegistryHolder.REGISTRY


def test_redefining_a_class_name_replaces_registry_entry():
    class Gamma(BaseRegisteredClass):
        version = 1

    first = Gamma

    class Gamma(BaseRegisteredClass):  # noqa: F811
        version = 2

    assert RegistryHolder.REGISTRY['Gamma'] is Gamma
    assert RegistryHolder.REGISTRY['Gamma'] is not first
    assert RegistryHolder.REGISTRY['Gamma'].version == 2
