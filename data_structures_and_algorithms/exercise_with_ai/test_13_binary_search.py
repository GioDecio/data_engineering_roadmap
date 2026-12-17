import pytest
from _13_binary_search import binary_search


@pytest.mark.parametrize(
    "func",
    [binary_search],
)
@pytest.mark.parametrize(
    "nums, target, expected",
    [
        # --- original cases ---
        pytest.param([1, 2, 3, 4, 5], 1, True, id="example_1"),
        pytest.param([0], 0, True, id="example_2_single_zero"),
        pytest.param([5], 5, True, id="single_non_zero"),
        # --- empty list ---
        pytest.param([], 3, False, id="empty"),
        # --- single element, not found ---
        pytest.param([5], 4, False, id="single_target_smaller"),
        pytest.param([5], 6, False, id="single_target_bigger"),
        # # --- two elements ---
        pytest.param([1, 2], 1, True, id="two_first"),
        pytest.param([1, 2], 2, True, id="two_last"),
        pytest.param([1, 3], 2, False, id="two_missing_between"),
        pytest.param([1, 2], 0, False, id="two_below"),
        pytest.param([1, 2], 3, False, id="two_above"),
        # --- odd length: each position ---
        pytest.param([1, 2, 3, 4, 5], 3, True, id="odd_middle"),
        pytest.param([1, 2, 3, 4, 5], 5, True, id="odd_last"),
        pytest.param([1, 2, 3, 4, 5], 2, True, id="odd_left_of_middle"),
        pytest.param([1, 2, 3, 4, 5], 4, True, id="odd_right_of_middle"),
        # --- even length: each position ---
        pytest.param([10, 20, 30, 40], 10, True, id="even_first"),
        pytest.param([10, 20, 30, 40], 20, True, id="even_second"),
        pytest.param([10, 20, 30, 40], 30, True, id="even_third"),
        pytest.param([10, 20, 30, 40], 40, True, id="even_last"),
        # --- not found: outside the range ---
        pytest.param([1, 2, 3, 4, 5], 0, False, id="below_min"),
        pytest.param([1, 2, 3, 4, 5], 6, False, id="above_max"),
        pytest.param([1, 2, 3, 4, 5], -100, False, id="far_below"),
        pytest.param([1, 2, 3, 4, 5], 100, False, id="far_above"),
        # --- not found: gaps inside the range ---
        pytest.param([1, 3, 5, 7, 9], 4, False, id="gap_middle"),
        pytest.param([1, 3, 5, 7, 9], 2, False, id="gap_near_start"),
        pytest.param([1, 3, 5, 7, 9], 8, False, id="gap_near_end"),
        pytest.param([10, 20, 30, 40], 25, False, id="even_gap_middle"),
        # --- negatives and zero ---
        pytest.param([-5, -3, -1, 0, 2], -3, True, id="negative_found"),
        pytest.param([-5, -3, -1, 0, 2], 0, True, id="zero_among_negatives"),
        pytest.param([-5, -3, -1, 0, 2], -2, False, id="negative_missing"),
        pytest.param([-10, -5], -10, True, id="all_negative_first"),
        # --- duplicates ---
        pytest.param([1, 2, 2, 2, 3], 2, True, id="duplicates_target"),
        pytest.param([7, 7, 7, 7], 7, True, id="all_same_found"),
        pytest.param([7, 7, 7, 7], 6, False, id="all_same_missing_below"),
        pytest.param([7, 7, 7, 7], 8, False, id="all_same_missing_above"),
        # --- large lists ---
        pytest.param(list(range(1000)), 0, True, id="large_first"),
        pytest.param(list(range(1000)), 999, True, id="large_last"),
        pytest.param(list(range(1000)), 500, True, id="large_middle"),
        pytest.param(list(range(1000)), 1000, False, id="large_above"),
        pytest.param(
            list(range(0, 1000, 2)), 501, False, id="large_even_only_odd_target"
        ),
        pytest.param(list(range(0, 1000, 2)), 998, True, id="large_even_only_last"),
    ],
)
def test_bimary_search(func, nums, target, expected):
    nums = list(nums)  # copy, so each func gets a fresh list
    result = func(nums, target)
    assert result == expected
