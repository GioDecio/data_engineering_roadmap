import pytest
from _1_two_sums import (
    two_sums_dict_redo,
    two_sums_set_redo,
    two_sums_with_dict,
    two_sums_with_set,
)


@pytest.mark.parametrize(
    "func",
    [two_sums_with_set, two_sums_with_dict, two_sums_set_redo, two_sums_dict_redo],
)
@pytest.mark.parametrize(
    "nums, target, expected",
    [
        pytest.param([2, 7, 11, 15], 9, [0, 1], id="example"),
        pytest.param([2, 7, 11, 15], 13, [0, 2], id="first_and_third"),
        pytest.param([2, 7, 11, 15], 18, [1, 2], id="middle_pair"),
        pytest.param([-3, 4, 3, 90], 0, [0, 2], id="negatives"),
        pytest.param([3, 3], 6, [0, 1], id="duplicates"),
        pytest.param([1, 5, 9, 14, 20], 34, [3, 4], id="pair_at_end"),
        pytest.param([3, 2, 4], 6, [1, 2], id="no_same_element_twice"),
    ],
)
def test_two_sums(func, nums, target, expected):
    assert sorted(func(nums, target)) == list(expected)
