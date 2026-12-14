#!/usr/bin/env python
# -*- coding: utf-8 -*-
import importlib

module = importlib.import_module("patterns.structural.3-tier")

Data = module.Data
BusinessLogic = module.BusinessLogic
Ui = module.Ui


def test_data_descriptor_returns_products(capsys):
    data = Data()
    result = data.__get__(None, object)
    assert result['products'] == Data.products
    assert capsys.readouterr().out.strip() == "(Fetching from Data Store)"


def test_business_logic_product_list():
    business_logic = BusinessLogic()
    assert set(business_logic.product_list()) == {'milk', 'eggs', 'cheese'}


def test_business_logic_product_information():
    business_logic = BusinessLogic()
    assert business_logic.product_information('cheese') == {'price': 2.00, 'quantity': 10}
    assert business_logic.product_information('arepas') is None


def test_ui_lists_products(capsys):
    Ui().get_product_list()
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == 'PRODUCT LIST:'
    assert lines[1] == '(Fetching from Data Store)'
    assert set(lines[2:5]) == {'milk', 'eggs', 'cheese'}
    assert lines[5] == ''


def test_ui_shows_product_information(capsys):
    Ui().get_product_information('cheese')
    assert capsys.readouterr().out.splitlines() == [
        '(Fetching from Data Store)',
        'PRODUCT INFORMATION:',
        'Name: Cheese, Price: 2.00, Quantity: 10',
    ]


def test_ui_reports_missing_product(capsys):
    Ui().get_product_information('arepas')
    assert capsys.readouterr().out.splitlines() == [
        '(Fetching from Data Store)',
        'That product "arepas" does not exist in the records',
    ]
