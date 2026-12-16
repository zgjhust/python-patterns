#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Chaining method (fluent interface) pattern.

Methods return an object that supports the next call, so a sequence of
operations can be expressed as one chained expression.

*References:
https://en.wikipedia.org/wiki/Method_chaining
https://martinfowler.com/bliki/FluentInterface.html

*TL;DR80
Continues calling methods by returning the next object to call.

*Examples in Python ecosystem:
- Django QuerySets: https://docs.djangoproject.com/en/stable/ref/models/querysets/
- pandas method chaining: https://pandas.pydata.org/docs/user_guide/cookbook.html
"""


class Person(object):
    def __init__(self, name, action):
        self.name = name
        self.action = action

    def do_action(self):
        print(self.name, self.action.name, end=' ')
        return self.action


class Action(object):
    def __init__(self, name):
        self.name = name

    def amount(self, val):
        print(val, end=' ')
        return self

    def stop(self):
        print('then stop')


def main():
    move = Action('move')
    person = Person('Jack', move)
    person.do_action().amount('5m').stop()


if __name__ == '__main__':
    main()


OUTPUT = """
Jack move 5m then stop
"""  # noqa
