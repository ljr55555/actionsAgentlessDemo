import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from word_stats import count_words, format_report, top_words  # noqa: E402


def test_count_words_basic():
    result = count_words("The cat sat on the mat. The cat ran.")
    assert result["the"] == 3
    assert result["cat"] == 2
    assert result["sat"] == 1


def test_count_words_is_case_insensitive():
    result = count_words("Dog dog DOG")
    assert result["dog"] == 3


def test_top_words_respects_limit():
    text = "a a a b b c"
    assert top_words(text, 2) == [("a", 3), ("b", 2)]


def test_format_report_empty():
    assert format_report([]) == "No words found."


def test_format_report_alignment():
    report = format_report([("aa", 2), ("b", 1)])
    lines = report.splitlines()
    assert lines[0].startswith("aa")
    assert lines[1].startswith("b ")
