#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Registry pattern: keep track of all subclasses of a given class.

A metaclass records every class derived from ``BaseRegisteredClass`` in a
registry dictionary keyed by the class name, so implementations can be looked
up by name later without importing them eagerly.

*Where is the pattern used practically?
Class and plugin registries (see "Examples in Python ecosystem").

*References:
https://docs.python.org/3/reference/datamodel.html#metaclasses
https://docs.python.org/3/reference/datamodel.html#object.__init_subclass__

*TL;DR80
Keeps track of all subclasses of a given class.

*Examples in Python ecosystem:
- Django's application registry: https://docs.djangoproject.com/en/stable/ref/applications/
- SQLAlchemy's declarative class registry: https://docs.sqlalchemy.org/en/20/orm/mapping_api.html
"""


class RegistryHolder(type):

    REGISTRY = {}

    def __new__(cls, name, bases, attrs):
        new_cls = type.__new__(cls, name, bases, attrs)
        """
            Here the name of the class is used as key but it could be any class
            parameter.
        """
        cls.REGISTRY[new_cls.__name__] = new_cls
        return new_cls

    @classmethod
    def get_registry(cls):
        return dict(cls.REGISTRY)


class BaseRegisteredClass(metaclass=RegistryHolder):
    """
    Any class that will inherits from BaseRegisteredClass will be included
    inside the dict RegistryHolder.REGISTRY, the key being the name of the
    class and the associated value, the class itself.
    """


def main():
    # Allow the demo to be run more than once in the same process.
    RegistryHolder.REGISTRY.pop('ClassRegistree', None)

    print('Before subclassing:')
    print(sorted(RegistryHolder.REGISTRY))

    class ClassRegistree(BaseRegisteredClass):
        def __init__(self, *args, **kwargs):
            pass

    print('After subclassing:')
    print(sorted(RegistryHolder.REGISTRY))


if __name__ == "__main__":
    main()


OUTPUT = """
Before subclassing:
['BaseRegisteredClass']
After subclassing:
['BaseRegisteredClass', 'ClassRegistree']
"""  # noqa
