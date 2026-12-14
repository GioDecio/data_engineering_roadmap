import pytest
from _11_maximum_average_subarray_i import find_max_average


@pytest.mark.parametrize("func", [find_max_average])
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        pytest.param([1, 12, -5, -6, 50, 3], 4, 12.75, id="example_1"),
        pytest.param([5], 1, 5.0, id="example_2_single_element"),
        pytest.param([1, 2, 3], 3, 2.0, id="k_equals_length"),
        pytest.param([3, -1, 7], 1, 7.0, id="k_is_one"),
        pytest.param([9, 9, 1, 1], 2, 9.0, id="best_window_at_start"),
        pytest.param([1, 1, 9, 9], 2, 9.0, id="best_window_at_end"),
        pytest.param([-1, -2, -3], 2, -1.5, id="all_negative"),
        pytest.param([0, 0, 0], 2, 0.0, id="all_zeroes"),
        pytest.param([1, 2], 2, 1.5, id="non_integer_average"),
        # where the best window sits
        pytest.param([1, 5, 5, 1], 2, 5.0, id="best_window_in_middle"),
        pytest.param([2, 2, 2, 2], 2, 2.0, id="all_windows_tie"),
        # window sizes that stress the sliding update
        pytest.param([1, 3, 2, 8], 2, 5.0, id="k_is_two_no_interior"),
        pytest.param(
            [0, 10, 10, 0, 1, 1, 1], 4, 5.25, id="interior_changes_every_step"
        ),
        pytest.param([-10, 10, -3], 3, -1.0, id="k_equals_length_mixed_signs"),
        # signs
        pytest.param([-3, -1, -2], 1, -1.0, id="k_is_one_all_negative"),
        pytest.param([-5, 10, -1, 10, -5], 3, 19 / 3, id="best_window_has_negative"),
        pytest.param([1, 0, 0], 3, 1 / 3, id="repeating_decimal_average"),
        # constraint limits
        pytest.param([10_000] * 5, 5, 10_000.0, id="max_values"),
        pytest.param([-10_000] * 3, 2, -10_000.0, id="min_values"),
        pytest.param(list(range(100_000)), 1, 99_999.0, id="long_input_k_is_one"),
        pytest.param(
            list(range(100_000)), 50_000, 74_999.5, id="long_input_half_window"
        ),
        pytest.param(
            list(range(100_000)), 100_000, 49_999.5, id="long_input_k_equals_length"
        ),
    ],
)
def test_find_max_average(func, nums, k, expected):
    assert func(nums, k) == pytest.approx(expected)
