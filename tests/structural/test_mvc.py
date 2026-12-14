#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pytest

from patterns.structural.mvc import (
    ConsoleView,
    Controller,
    Model,
    ProductModel,
    View,
)


def test_product_model_iterates_products():
    assert list(ProductModel()) == ['milk', 'eggs', 'cheese']


def test_product_model_get_returns_item():
    model = ProductModel()
    cheese = model.get('cheese')
    assert cheese['price'] == 2.00
    assert cheese['quantity'] == 10
    assert str(cheese['price']) == '2.00'


def test_product_model_get_unknown_raises_key_error():
    with pytest.raises(KeyError, match='not in the model'):
        ProductModel().get('arepas')


def test_price_formats_with_two_decimals():
    price = ProductModel.Price(1.5)
    assert str(price) == '1.50'
    assert price + 0.5 == 2.0


def test_product_model_item_type():
    assert ProductModel.item_type == 'product'
    assert ProductModel().item_type == 'product'


def test_model_base_methods_are_not_implemented():
    model = Model()
    with pytest.raises(NotImplementedError):
        list(model)
    with pytest.raises(NotImplementedError):
        model.get('x')
    with pytest.raises(NotImplementedError):
        model.item_type


def test_view_base_methods_are_not_implemented():
    view = View()
    with pytest.raises(NotImplementedError):
        view.show_item_list('product', [])
    with pytest.raises(NotImplementedError):
        view.show_item_information('product', 'cheese', {})
    with pytest.raises(NotImplementedError):
        view.item_not_found('product', 'cheese')


def test_console_view_shows_item_list(capsys):
    ConsoleView().show_item_list('product', ['cheese', 'eggs'])
    assert capsys.readouterr().out.splitlines() == [
        'PRODUCT LIST:',
        'cheese',
        'eggs',
        '',
    ]


def test_console_view_capitalizer():
    assert ConsoleView.capitalizer('PRICE') == 'Price'
    assert ConsoleView.capitalizer('quantity') == 'Quantity'


def test_console_view_shows_item_information(capsys):
    ConsoleView().show_item_information('product', 'cheese', {'price': '2.00', 'quantity': 10})
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == 'PRODUCT INFORMATION:'
    assert lines[1] == 'Name: cheese, Price: 2.00, Quantity: 10'
    assert lines[2] == ''


def test_console_view_reports_missing_item(capsys):
    ConsoleView().item_not_found('product', 'arepas')
    assert capsys.readouterr().out.strip() == 'That product "arepas" does not exist in the records'


def test_controller_shows_items(capsys):
    Controller(ProductModel(), ConsoleView()).show_items()
    assert capsys.readouterr().out.splitlines()[:4] == [
        'PRODUCT LIST:',
        'milk',
        'eggs',
        'cheese',
    ]


def test_controller_shows_item_information(capsys):
    controller = Controller(ProductModel(), ConsoleView())
    controller.show_item_information('cheese')
    assert 'Name: cheese, Price: 2.00, Quantity: 10' in capsys.readouterr().out


def test_controller_reports_missing_item(capsys):
    controller = Controller(ProductModel(), ConsoleView())
    controller.show_item_information('arepas')
    out = capsys.readouterr().out
    assert 'That product "arepas" does not exist in the records' in out
