import pytest
from _14_valid_anagram_redo import is_anagram


@pytest.mark.parametrize(
    "s, t, expected",
    [
        pytest.param("anagram", "nagaram", True, id="example_1"),
        pytest.param("rat", "car", False, id="example_2"),
        pytest.param("a", "a", True, id="single_same"),
        pytest.param("a", "b", False, id="single_different"),
        pytest.param("listen", "listen", True, id="same_word"),
        pytest.param("ab", "abc", False, id="t_longer"),
        pytest.param("abc", "ab", False, id="s_longer"),
        pytest.param("aab", "abb", False, id="same_letters_different_counts"),
        pytest.param("aabb", "bbaa", True, id="repeated_letters"),
        pytest.param("ac", "bb", False, id="same_length_no_shared_letters"),
        # --- two letters ---
        pytest.param("ab", "ba", True, id="two_swapped"),
        pytest.param("ab", "ab", True, id="two_same_order"),
        pytest.param("aa", "ab", False, id="two_one_letter_changed"),
        pytest.param("ab", "aa", False, id="two_one_letter_changed_reversed"),
        # --- real words ---
        pytest.param("listen", "silent", True, id="listen_silent"),
        pytest.param("triangle", "integral", True, id="triangle_integral"),
        pytest.param("hello", "world", False, id="hello_world"),
        pytest.param("abcd", "dcba", True, id="reversed"),
        # --- same letters, different counts ---
        pytest.param("aaab", "abbb", False, id="counts_three_one_vs_one_three"),
        pytest.param("aabbcc", "aabbbc", False, id="counts_differ_on_last_letters"),
        pytest.param("aaaa", "aaa", False, id="one_letter_s_longer"),
        pytest.param("aaa", "aaaa", False, id="one_letter_t_longer"),
        # --- only one letter differs ---
        pytest.param("abcde", "abcdf", False, id="last_letter_differs"),
        pytest.param("xbcde", "abcde", False, id="first_letter_differs"),
        # --- same sum of character codes, different letters ---
        pytest.param("ad", "bc", False, id="same_code_sum"),
        # --- whole alphabet ---
        pytest.param(
            "abcdefghijklmnopqrstuvwxyz",
            "zyxwvutsrqponmlkjihgfedcba",
            True,
            id="alphabet_reversed",
        ),
        # --- large strings (max length 5 * 10^4) ---
        pytest.param("ab" * 25_000, "ba" * 25_000, True, id="large_true"),
        pytest.param(
            "a" * 50_000, "a" * 49_999 + "b", False, id="large_last_letter_differs"
        ),
    ],
)
def test_is_anagram(s, t, expected):
    assert is_anagram(s, t) is expected
