import pytest
from module.number_to_word import number_to_word


def test_single_digit():
    assert number_to_word("5") == "Five"
    assert number_to_word("0") == "Zero"


def test_negative_single_digit():
    assert number_to_word("-7") == "Minus Seven"


def test_teens():
    assert number_to_word("10") == "Ten"
    assert number_to_word("15") == "Fifteen"


def test_two_digit_numbers():
    assert number_to_word("20") == "Twenty"
    assert number_to_word("42") == "Forty Two"
    assert number_to_word("99") == "Ninety Nine"


def test_invalid_inputs():
    assert number_to_word("123") == "Invalid input"
    assert number_to_word("a") == "Invalid input"
    assert number_to_word("--5") == "Invalid input"
