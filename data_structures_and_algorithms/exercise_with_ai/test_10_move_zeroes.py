import pytest
from _10_move_zeroes import (
    move_zeroes_brute_force,
    move_zeroes_double_pointer,
    move_zeroes_redo,
    move_zeroes_redo2,
)


@pytest.mark.parametrize(
    "func",
    [
        move_zeroes_brute_force,
        move_zeroes_double_pointer,
        move_zeroes_redo,
        move_zeroes_redo2,
    ],
)
@pytest.mark.parametrize(
    "nums, expected",
    [
        pytest.param([0, 1, 0, 3, 12], [1, 3, 12, 0, 0], id="example_1"),
        pytest.param([0], [0], id="example_2_single_zero"),
        pytest.param([5], [5], id="single_non_zero"),
        pytest.param([1, 2, 3], [1, 2, 3], id="no_zeroes"),
        pytest.param([0, 0, 0], [0, 0, 0], id="all_zeroes"),
        pytest.param([1, 2, 0, 0], [1, 2, 0, 0], id="zeroes_already_at_end"),
        pytest.param([0, 0, 1, 2], [1, 2, 0, 0], id="zeroes_all_at_start"),
        pytest.param([0, 1, 2], [1, 2, 0], id="one_zero_then_two_numbers"),
        pytest.param([4, 0, 5, 0, 6], [4, 5, 6, 0, 0], id="alternating"),
        pytest.param([-1, 0, -2, 0], [-1, -2, 0, 0], id="negative_numbers"),
        pytest.param([3, 1, 0, 2], [3, 1, 2, 0], id="order_kept_not_sorted"),
    ],
)
def test_move_zeroes(func, nums, expected):
    nums = list(nums)  # copy, so each func gets a fresh list
    result = func(nums)
    assert result is None
    assert nums == expected
