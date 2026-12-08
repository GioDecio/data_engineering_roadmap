# Given an array of strings strs, group the anagrams together.
# You can return the answer in any order.

# An anagram is a word formed by rearranging the letters of another word,
# using all the original letters exactly once.

# Example 1

# Input:  strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
# Output: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]

# (The order of the groups, and of the words inside a group, does not matter.)

# Example 2

# Input:  strs = [""]
# Output: [[""]]

# Example 3

# Input:  strs = ["a"]
# Output: [["a"]]

# Constraints
# - 1 <= len(strs) <= 10^4
# - 0 <= len(strs[i]) <= 100
# - strs[i] contains only lowercase English letters.


def group_anagrams(strs: list[str]) -> list[list[str]]:

    _dict = {}
    for w in strs:
        right_key = tuple(sorted(w))
        if right_key in _dict:
            _dict[right_key].append(w)
        else:
            _dict[right_key] = [w]

    return [v for v in _dict.values()]


# Log (2026-12-04)
# Pattern: hash map with a canonical key (group by signature)
# Mistakes: variable assigned inside the `if` but also used in the `else`
# Complexity: time O(n * k log k), space O(n * k)


def group_anagrams_redo(strs: list[str]) -> list[list[str]]:

    _dict = {}
    for word in strs:
        group = tuple(sorted(word))
        if group in _dict:
            _dict[group].append(word)
        else:
            _dict[group] = [word]

    return [v for v in _dict.values()]


# Redo (2026-12-08): `set` loses the letter counts, so it can't be the key


# Written by Claude: same hash map, but the key is the letter count
# Complexity: time O(n * k), space O(n * k)
def group_anagrams_count(strs: list[str]) -> list[list[str]]:
    groups = {}
    for word in strs:
        counts = [0] * 26  # one slot per letter
        for letter in word:
            counts[ord(letter) - ord("a")] += 1
        key = tuple(counts)  # freeze it: lists can't be keys
        if key in groups:
            groups[key].append(word)
        else:
            groups[key] = [word]

    return list(groups.values())
