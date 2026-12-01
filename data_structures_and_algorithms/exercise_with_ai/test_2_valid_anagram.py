import pytest
from _2_valid_anagram import is_anagram_one_dict, is_anagram_two_dict, valid_anagram_redo


@pytest.mark.parametrize(
    "func", [is_anagram_one_dict, is_anagram_two_dict, valid_anagram_redo]
)
@pytest.mark.parametrize(
    "s, t, expected",
    [
        pytest.param("anagram", "nagaram", True, id="example_true"),
        pytest.param("rat", "car", False, id="example_false"),
        pytest.param("abc", "ab", False, id="different_lengths"),
        pytest.param("a", "a", True, id="single_letter_same"),
        pytest.param("a", "b", False, id="single_letter_different"),
        pytest.param("listen", "listen", True, id="identical_words"),
        pytest.param("abc", "cba", True, id="reversed_word"),
        pytest.param("aabb", "bbaa", True, id="repeated_letters"),
        pytest.param("aab", "abb", False, id="same_letters_different_counts"),
    ],
)
def test_is_anagram(func, s, t, expected):
    assert func(s, t) == expected
