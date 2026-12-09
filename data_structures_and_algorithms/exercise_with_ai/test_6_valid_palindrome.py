import pytest
from _6_valid_palindrome import is_palindrome, is_palindrome_redo, is_palindrome_regex


@pytest.mark.parametrize(
    "func", [is_palindrome, is_palindrome_regex, is_palindrome_redo]
)
@pytest.mark.parametrize(
    "s, expected",
    [
        pytest.param("A man, a plan, a canal: Panama", True, id="example_1"),
        pytest.param("race a car", False, id="example_2"),
        pytest.param(" ", True, id="example_3_only_space"),
        pytest.param("a", True, id="single_letter"),
        pytest.param("ab", False, id="two_different"),
        pytest.param("aa", True, id="two_equal"),
        pytest.param("abba", True, id="even_length"),
        pytest.param("abcba", True, id="odd_length"),
        pytest.param("abca", False, id="mismatch_in_middle"),
        pytest.param("Aa", True, id="mixed_case"),
        pytest.param(".,!?", True, id="only_punctuation"),
        pytest.param("a.", True, id="punctuation_at_end"),
        pytest.param(".a", True, id="punctuation_at_start"),
        pytest.param("a,,,,b,,,a", True, id="many_separators"),
        pytest.param("ab,,,", False, id="mismatch_before_punctuation"),
        pytest.param("0P", False, id="digit_and_letter"),
        pytest.param("12321", True, id="digits_palindrome"),
        pytest.param("1a2", False, id="digits_mismatch"),
        pytest.param("a_b_a", True, id="underscore_ignored"),
        pytest.param("." * 200_000, True, id="max_length_punctuation"),
        pytest.param("a" * 200_000, True, id="max_length_letters"),
    ],
)
def test_is_palindrome(func, s, expected):
    assert func(s) is expected
