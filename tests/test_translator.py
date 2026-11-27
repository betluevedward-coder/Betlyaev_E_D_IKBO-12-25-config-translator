"""Tests for configuration translator."""
from src.config_translator.parser import parse_code
from src.config_translator.evaluator import Evaluator
from src.config_translator.converter import to_xml


def test_basic_math():
    """Tests basic numbers and variables."""
    code = "let a = 10; let b = ^(+ a 5);"
    tree = parse_code(code)
    res = Evaluator().evaluate(tree)
    assert res["a"] == 10
    assert res["b"] == 15


def test_arrays_and_sort():
    """Tests arrays and sort function."""
    code = "let arr = [5, 2, 8]; let sortedarr = ^(sort arr);"
    tree = parse_code(code)
    res = Evaluator().evaluate(tree)
    assert res["arr"] == [5, 2, 8]
    assert res["sortedarr"] == [2, 5, 8]


def test_xml_conversion():
    """Tests conversion to XML."""
    code = "a = 5; b = [1, 2];"
    tree = parse_code(code)
    res = Evaluator().evaluate(tree)
    xml = to_xml(res)
    assert "<a>5</a>" in xml
    assert "<item>1</item>" in xml
    assert "<item>2</item>" in xml