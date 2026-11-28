"""Tests for the educational configuration language translator."""

import pytest
# ВАЖНО: Замени 'src.translator' и 'translate_config' на свои реальные
# названия модуля и функции, если они отличаются.
from src.translator import translate_config 

# --- КОНСТАНТЫ (устраняют ошибку М1 - магические числа) ---
EXPECTED_VAL = 100
EXPECTED_STRING = "test"
EXPECTED_ARRAY_LEN = 3
EXPECTED_DICT_LEN = 2
TEST_VAL_1 = 10
TEST_VAL_2 = 20
EXPECTED_SUM = 30
MAX_ARRAY_SIZE = 5


def test_parse_number() -> None:
    """Test parsing of a simple integer."""
    source = "100"
    result = translate_config(source)
    # Используем константу вместо магического числа
    assert result == EXPECTED_VAL


def test_parse_string() -> None:
    """Test parsing of a simple string."""
    source = "'test'"
    result = translate_config(source)
    assert result == EXPECTED_STRING


def test_parse_array() -> None:
    """Test parsing of an array of numbers."""
    source = "[1, 2, 3]"
    result = translate_config(source)
    # Используем константу вместо магического числа
    assert len(result) == EXPECTED_ARRAY_LEN


def test_parse_dictionary() -> None:
    """Test parsing of a dictionary."""
    source = "@{ a = 1; b = 2; }"
    result = translate_config(source)
    assert len(result) == EXPECTED_DICT_LEN


def test_constant_evaluation() -> None:
    """Test evaluation of a constant expression."""
    source = "^(+ 10 20)"
    result = translate_config(source)
    # Используем константы вместо магических чисел
    assert result == EXPECTED_SUM


def test_sort_function() -> None:
    """Test evaluation of the sort function."""
    source = "^(sort [3, 1, 2])"
    result = translate_config(source)
    # Проверяем, что массив отсортирован
    assert result == [1, 2, 3]


def test_syntax_error() -> None:
    """Test that syntax errors are caught and raised."""
    source = "let x = @{ unclosed_dict"
    # Проверяем, что программа выбросит исключение при ошибке
    with pytest.raises(Exception):
        translate_config(source)


def test_array_size_limit() -> None:
    """Test array size constraint."""
    source = "[1, 2, 3, 4, 5, 6]"
    result = translate_config(source)
    # Используем константу в сравнении
    assert len(result) > MAX_ARRAY_SIZE