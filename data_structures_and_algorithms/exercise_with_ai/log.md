# Log

Newest at the top. One entry per problem: pattern, mistakes, complexity.

## 2026-12-18

### Contains Duplicate (LC 217, redo): [_15_contains_duplicate_redo.py](_15_contains_duplicate_redo.py)
- **Time:** 5 min, alone
- **Pattern:** hash set (seen before?); first with a dict, then a set
- **Mistakes:** said space O(1); the set grows with the input, so it is O(n)
- **Complexity:** time O(n), space O(n)

### Valid Anagram (LC 242, redo): [_14_valid_anagram_redo.py](_14_valid_anagram_redo.py)
- **Time:** 10 min, alone
- **Pattern:** hash map (frequency count)
- **Mistakes:** read the statement too fast and solved is_palindrome first
- **Complexity:** time O(n), space O(1) (at most 26 keys, lowercase letters only)

## 2026-12-17

### Binary search: [_13_binary_search.py](_13_binary_search.py)
- **Time:** > 25 min
- **Pattern:** binary search (halve the range each step)
- **Mistakes:** `left = mid_idx` never moved (infinite loop); `left < right` skipped the last element
- **Complexity:** time O(log n), space O(1)

## 2026-12-16

### Contains Duplicate II (LC 219): [_12_contains_duplicate_ii.py](_12_contains_duplicate_ii.py)
- **Time:** > 25 min
- **Pattern:** fixed-size sliding window with a hash set (also: hash map of last index)
- **Mistakes:** returned on the first duplicate even when too far; kept the first index instead of the latest; set version: `nums.index()` (first occurrence, O(n) in loop), `seen.pop()` removes a random item, removed the position `i-k` instead of the value `nums[i-k]`
- **Complexity:** time O(n) both; space O(n) dict, O(k) set window

## 2026-12-12 (Saturday test)

Both problems: [exam_2026_12_12.py](saturday_tests/exam_2026_12_12.py).
**Result:** blank mind (brain fog, not timer anxiety); neither solved alone in 45 min, both solved after time with guiding questions.

### Problem 1, max profit
- **Time:** > 45 min (not solved within the test time)
- **Pattern:** sliding window, two pointers moving the same way (buy, sell)
- **Mistakes:** converging pointers at first; `left += 1` instead of `buy = sell`
- **Complexity:** time O(n), space O(1)

### Problem 2, max area
- **Time:** > 45 min (not solved within the test time)
- **Pattern:** two pointers converging, move the shorter line
- **Mistakes:** `right = len` (IndexError); equal heights -> infinite loop; area used the taller line; moved the taller pointer
- **Complexity:** time O(n), space O(1)

## 2026-12-11

### Move Zeroes (LC 283): [_10_move_zeroes.py](_10_move_zeroes.py)
- **Time:** > 25 min
- **Pattern:** two pointers, same direction (read/write, fast & slow); brute force first
- **Mistakes:** brute force lost the order (zero check outside the inner loop); in the two-pointer version moved write on a zero instead of on a non-zero
- **Complexity:** brute force time O(n^2), space O(1); two pointers time O(n), space O(1)

## 2026-12-10

### Best Time to Buy and Sell Stock (LC 121): [_9_best_time_to_buy_sell_stock.py](_9_best_time_to_buy_sell_stock.py)
- **Time:** > 25 min
- **Pattern:** sliding window (left = buy day, right = sell day, same direction, one pass)
- **Mistakes:** `left += 1` instead of `left = right` when a new lowest price appears
- **Complexity:** time O(n), space O(1)

## 2026-12-08

### 3Sum (LC 15): [_8_three_sum.py](_8_three_sum.py)
1. Sort the numbers.
2. Fix the first one, and look for the opposite sum with the other two.
3. Two fingers at the ends of the rest: sum too big, move the right one; too small, move the left one.
4. Do not repeat: skip equal values, for both the first and the second.

- **Time:** > 25 min
- **Pattern:** sort + two pointers
- **Mistakes:** `continue` without moving the pointer (infinite loop); `if` instead of `while` to skip duplicates
- **Complexity:** time O(n^2), space: to review

## 2026-12-07

### Container With Most Water (LC 11): [_7_water_container.py](_7_water_container.py)
- **Time:** > 25 min
- **Pattern:** two pointers (from both ends towards the middle)
- **Mistakes:** separate ifs instead of elif; kept the last area instead of the best one
- **Complexity:** time O(n), space O(1)

## 2026-12-05

### Valid Palindrome (LC 125): [_6_valid_palindrome.py](_6_valid_palindrome.py)
- **Time:** > 25 min
- **Pattern:** two pointers, skipping non-valid characters
- **Mistakes:** `s.lower()` on the whole string inside the loop (O(n^2))
- **Complexity:** time O(n), space O(1)

### Two Sum II (LC 167): [_5_two_sum_ii.py](_5_two_sum_ii.py)
- **Time:** > 25 min
- **Pattern:** two pointers (from both ends towards the middle)
- **Mistakes:** left and right reassigned inside the loop, losing each move
- **Complexity:** time O(n), space O(1)

## 2026-12-04

### Group Anagrams (LC 49): [_4_group_anagrams.py](_4_group_anagrams.py)
- **Time:** > 25 min
- **Pattern:** hash map with a canonical key (group by signature)
- **Mistakes:** variable assigned inside the `if` but also used in the `else`
- **Complexity:** time O(n * k log k), space O(n * k)

## 2026-12-01

### Contains Duplicate (LC 217): [_3_contains_duplicate.py](_3_contains_duplicate.py)
- **Time:** > 25 min
- **Pattern:** hash set, "have I already seen it?" (membership only, no value needed)
- **Mistakes:** none blocking; used index i only to read `nums[i]` (iterate values instead)
- **Complexity:** time O(n); space O(n), values can all be distinct (unlike 26 letters)

## 2026-11-30

### Valid Anagram (LC 242): [_2_valid_anagram.py](_2_valid_anagram.py)
- **Time:** > 25 min
- **Pattern:** hash map as a counter (value = how many times), vs Two Sum (value = index)
- **Mistakes:** started with a palindrome check (read the statement first); "char in t" ignored counts ("aab" vs "abb"); redundant "if" right after a return
- **Complexity:** time O(n); space O(1), at most 26 keys (O(k) with any Unicode). One-dict version: equal lengths + count never below zero => all counts end at 0

## No date

### Two Sum (LC 1): [_1_two_sums.py](_1_two_sums.py)

- **Time:** > 25 min

| Operation | How often | Set version | Dict version |
|---|---|---|---|
| for over the list | n steps | O(n) | O(n) |
| diff in seen | every step | O(1) each, O(n) in total | O(1) each, O(n) total |
| store n | every step | O(1) each, O(n) in total | O(1) each, O(n) total |
| find the second index | once | `nums.index(diff)`: O(n) | `seen[diff]`: O(1) |
| Total time | | O(n) (about two passes) | O(n) (one pass) |
| Space | | O(n) | O(n) |
