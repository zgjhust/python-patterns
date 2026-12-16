#!/usr/bin/env python
# -*- coding: utf-8 -*-
from patterns.structural.front_controller import (
    Dispatcher,
    MobileView,
    Request,
    RequestController,
    TabletView,
)


def test_request_type_is_normalized_to_lowercase():
    assert Request('mobile').type == 'mobile'
    assert Request('MOBILE').type == 'mobile'
    assert Request('Tablet').type == 'tablet'


def test_unknown_request_has_no_type():
    assert Request('desktop').type is None


def test_dispatch_mobile_and_tablet_requests(capsys):
    controller = RequestController()
    controller.dispatch_request(Request('mobile'))
    controller.dispatch_request(Request('tablet'))
    assert capsys.readouterr().out.splitlines() == [
        'Displaying mobile index page',
        'Displaying tablet index page',
    ]


def test_dispatch_unknown_request_type(capsys):
    RequestController().dispatch_request(Request('desktop'))
    assert capsys.readouterr().out.strip() == 'cant dispatch the request'


def test_dispatch_rejects_non_request_objects(capsys):
    RequestController().dispatch_request('mobile')
    assert capsys.readouterr().out.strip() == 'request must be a Request object'


def test_dispatcher_holds_views(capsys):
    dispatcher = Dispatcher()
    assert isinstance(dispatcher.mobile_view, MobileView)
    assert isinstance(dispatcher.tablet_view, TabletView)
    dispatcher.dispatch(Request('mobile'))
    assert capsys.readouterr().out.strip() == 'Displaying mobile index page'
