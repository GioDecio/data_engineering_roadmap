import pytest
from _12_contains_duplicate_ii import (
    contains_nearby_duplicate,
    contains_nearby_duplicate_set,
)


@pytest.mark.parametrize(
    "func", [contains_nearby_duplicate, contains_nearby_duplicate_set]
)
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        pytest.param([1, 2, 3, 1], 3, True, id="example_1"),
        pytest.param([1, 0, 1, 1], 1, True, id="example_2"),
        pytest.param([1, 2, 3, 1, 2, 3], 2, False, id="example_3"),
        # no duplicates at all
        pytest.param([1], 0, False, id="single_element"),
        pytest.param([1, 2, 3], 3, False, id="no_duplicates"),
        # boundary on the distance
        pytest.param([1, 1], 0, False, id="k_zero_adjacent_duplicate"),
        pytest.param([1, 1], 1, True, id="adjacent_duplicate_k_one"),
        pytest.param([1, 2, 1], 2, True, id="distance_exactly_k"),
        pytest.param([1, 2, 3, 1], 2, False, id="distance_k_plus_one"),
        pytest.param([1, 2, 1], 100, True, id="k_larger_than_length"),
        # first duplicate pair too far, a later pair close enough
        pytest.param([1, 2, 3, 1, 1], 1, True, id="later_pair_close_enough"),
        pytest.param([7, 1, 2, 3, 7, 4, 7], 2, True, id="value_three_times"),
        pytest.param([5, 6, 7, 5, 6, 6], 1, True, id="other_value_close_later"),
        # signs and constraint limits
        pytest.param([-1, -2, -1], 2, True, id="negative_values"),
        pytest.param([10**9, -(10**9), 10**9], 1, False, id="extreme_values_too_far"),
        pytest.param(list(range(100_000)), 100_000, False, id="long_no_duplicates"),
        pytest.param(
            list(range(99_999)) + [0], 99_999, True, id="long_duplicate_at_ends_ok"
        ),
        pytest.param(
            list(range(99_999)) + [0], 99_998, False, id="long_duplicate_at_ends_far"
        ),
    ],
)
def test_contains_nearby_duplicate(func, nums, k, expected):
    assert func(nums, k) is expected
