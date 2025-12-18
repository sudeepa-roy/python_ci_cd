import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLI_PATH = PROJECT_ROOT / "module" / "number_to_word.py"


def run_cli(arg):
    result = subprocess.run(
        [sys.executable, str(CLI_PATH), arg],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()


def test_cli_single_digit():
    assert run_cli("5") == "Five"


def test_cli_negative_number():
    assert run_cli("-8") == "Minus Eight"


def test_cli_two_digit_number():
    assert run_cli("34") == "Thirty Four"


def test_cli_invalid_input():
    assert run_cli("xyz") == "Invalid input"
