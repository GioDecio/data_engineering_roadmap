import pytest
from _5_two_sum_ii import two_sum_sorted, two_sums_ii_redo


@pytest.mark.parametrize("func", [two_sum_sorted, two_sums_ii_redo])
@pytest.mark.parametrize(
    "numbers, target, expected",
    [
        pytest.param([2, 7, 11, 15], 9, [1, 2], id="example_1"),
        pytest.param([2, 3, 4], 6, [1, 3], id="example_2"),
        pytest.param([-1, 0], -1, [1, 2], id="example_3"),
        pytest.param([2, 7, 11, 15], 26, [3, 4], id="pair_at_end"),
        pytest.param([2, 7, 11, 15], 18, [2, 3], id="pair_in_middle"),
        pytest.param([2, 7, 11, 15], 17, [1, 4], id="first_and_last"),
        pytest.param([3, 3], 6, [1, 2], id="two_equal_values"),
        pytest.param([1, 3, 3, 9], 6, [2, 3], id="duplicates_in_middle"),
        pytest.param([0, 0, 3, 4], 0, [1, 2], id="zeros_target_zero"),
        pytest.param([-10, -5, -2, 1], -15, [1, 2], id="all_negative_pair"),
        pytest.param([-3, 2, 4, 8], 5, [1, 4], id="negative_and_positive"),
        pytest.param([1, 2, 3, 4, 9, 20], 29, [5, 6], id="many_left_moves"),
        pytest.param([1, 2, 30, 40, 50, 60], 3, [1, 2], id="many_right_moves"),
        pytest.param(
            [1] * 29_998 + [500, 600], 1100, [29_999, 30_000], id="max_length"
        ),
        pytest.param([1, 3], 6, None, id="no_element_reused"),
    ],
)
def test_two_sum_sorted(func, numbers, target, expected):
    assert func(numbers, target) == expected


def test_input_is_not_modified():
    numbers = [2, 7, 11, 15]
    two_sum_sorted(numbers, 18)
    assert numbers == [2, 7, 11, 15]
