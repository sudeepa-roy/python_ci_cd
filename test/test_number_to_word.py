import pytest
from module.number_to_word import number_to_word


@pytest.mark.parametrize(
    "input_value, expected_output",
    [
        ("0", "Zero"),
        ("5", "Five"),
        ("9", "Nine"),
        ("-3", "Minus Three"),
        ("10", "Ten"),
        ("15", "Fifteen"),
        ("20", "Twenty"),
        ("42", "Forty Two"),
        ("99", "Ninety Nine"),
        ("123", "Invalid input"),
        ("abc", "Invalid input"),
        ("--5", "Invalid input"),
        ("", "Invalid input"),
    ]
)
def test_number_to_word(input_value, expected_output):
    assert number_to_word(input_value) == expected_output
