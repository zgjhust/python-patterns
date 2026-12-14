import importlib
import io
from contextlib import redirect_stdout

import pytest

MODULES = [
    "patterns.behavioral.catalog",
    "patterns.behavioral.chain_of_responsibility",
    "patterns.behavioral.chaining_method",
    "patterns.behavioral.command",
    "patterns.behavioral.iterator",
    "patterns.behavioral.mediator",
    "patterns.behavioral.memento",
    "patterns.behavioral.observer",
    "patterns.behavioral.publish_subscribe",
    "patterns.behavioral.registry",
    "patterns.behavioral.specification",
    "patterns.behavioral.state",
    "patterns.behavioral.strategy",
    "patterns.behavioral.template",
    "patterns.behavioral.visitor",
    "patterns.creational.abstract_factory",
    "patterns.creational.borg",
    "patterns.creational.builder",
    "patterns.creational.factory_method",
    "patterns.creational.lazy_evaluation",
    "patterns.creational.pool",
    "patterns.creational.prototype",
    "patterns.structural.3-tier",
    "patterns.structural.adapter",
    "patterns.structural.bridge",
    "patterns.structural.composite",
    "patterns.structural.decorator",
    "patterns.structural.facade",
    "patterns.structural.flyweight",
    "patterns.structural.front_controller",
    "patterns.structural.mvc",
    "patterns.structural.proxy",
    "patterns.other.blackboard",
    "patterns.other.graph_search",
]


@pytest.mark.parametrize("module_name", MODULES)
def test_output(module_name):
    module = importlib.import_module(module_name)
    f = io.StringIO()
    with redirect_stdout(f):
        module.main()

    real_output = f.getvalue().strip()
    expected_output = module.OUTPUT.strip()
    assert real_output == expected_output
