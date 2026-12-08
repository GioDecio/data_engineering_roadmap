import random
from collections import Counter
from string import ascii_lowercase

import pytest
from _4_group_anagrams import (
    group_anagrams,
    group_anagrams_count,
    group_anagrams_redo,
)


def normalize(groups):
    """Sort words inside each group, then the groups, so order does not matter."""
    return sorted(sorted(group) for group in groups)


@pytest.mark.parametrize(
    "func", [group_anagrams, group_anagrams_redo, group_anagrams_count]
)
@pytest.mark.parametrize(
    "strs, expected",
    [
        pytest.param(
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
            id="example",
        ),
        pytest.param([""], [[""]], id="empty_string"),
        pytest.param(["a"], [["a"]], id="single_word"),
        pytest.param(
            ["abc", "def", "ghi"], [["abc"], ["def"], ["ghi"]], id="no_anagrams"
        ),
        pytest.param(["abc", "cab", "bca"], [["abc", "bca", "cab"]], id="one_group"),
        pytest.param(["ab", "ab", "ba"], [["ab", "ab", "ba"]], id="duplicate_words"),
        pytest.param(
            ["aab", "abb"], [["aab"], ["abb"]], id="same_letters_different_counts"
        ),
        pytest.param(["a", "aa", "a"], [["a", "a"], ["aa"]], id="different_lengths"),
        pytest.param(["", "b", ""], [["", ""], ["b"]], id="empty_strings_mixed"),
        pytest.param(
            ["ab", "ba", "cd", "dc"], [["ab", "ba"], ["cd", "dc"]], id="two_pairs"
        ),
        pytest.param(
            ["abc", "ab", "a", ""], [["abc"], ["ab"], ["a"], [""]], id="prefixes"
        ),
        pytest.param(
            ["aaa", "aa", "a"], [["aaa"], ["aa"], ["a"]], id="one_letter_repeated"
        ),
        pytest.param(["ad", "bc"], [["ad"], ["bc"]], id="same_letter_sum"),
        pytest.param(["ac", "bb"], [["ac"], ["bb"]], id="same_length_same_sum"),
        pytest.param(
            ["abb", "aab", "bab", "aba"],
            [["abb", "bab"], ["aab", "aba"]],
            id="swapped_counts",
        ),
        pytest.param(["abc", "abd"], [["abc"], ["abd"]], id="one_letter_differs"),
        pytest.param(
            ["listen", "google", "silent", "enlist"],
            [["listen", "silent", "enlist"], ["google"]],
            id="real_words",
        ),
        pytest.param(["", "", ""], [["", "", ""]], id="only_empty_strings"),
        pytest.param(
            ["z" * 100, "z" * 99], [["z" * 100], ["z" * 99]], id="max_word_length"
        ),
        pytest.param(
            ["a" * 50 + "b" * 50, "ab" * 50],
            [["a" * 50 + "b" * 50, "ab" * 50]],
            id="long_anagrams",
        ),
        pytest.param(
            list(ascii_lowercase), [[c] for c in ascii_lowercase], id="whole_alphabet"
        ),
        pytest.param(
            ["abc", "acb", "bac", "bca", "cab", "cba"],
            [["abc", "acb", "bac", "bca", "cab", "cba"]],
            id="all_permutations",
        ),
        pytest.param(["a"] * 10_000, [["a"] * 10_000], id="max_list_length"),
    ],
)
def test_group_anagrams(func, strs, expected):
    assert normalize(func(strs)) == normalize(expected)


def test_input_is_not_modified():
    strs = ["tea", "bat", "eat"]
    group_anagrams(strs)
    assert strs == ["tea", "bat", "eat"]


@pytest.mark.parametrize("seed", range(500))
def test_random_inputs_respect_anagram_rules(seed):
    """Check the defining properties of a correct grouping on random words."""
    rng = random.Random(seed)
    strs = [
        "".join(rng.choices("abc", k=rng.randint(0, 5)))
        for _ in range(rng.randint(1, 60))
    ]

    groups = group_anagrams(strs)

    # every input word appears exactly as many times as in the input
    assert Counter(w for group in groups for w in group) == Counter(strs)
    # no empty groups, and words in a group have the same letter counts
    signatures = []
    for group in groups:
        assert group
        assert all(Counter(w) == Counter(group[0]) for w in group)
        signatures.append(frozenset(Counter(group[0]).items()))
    # two different groups are never anagrams of each other
    assert len(signatures) == len(set(signatures))
