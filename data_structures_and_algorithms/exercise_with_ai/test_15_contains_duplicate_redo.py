import pytest
from _15_contains_duplicate_redo import contains_duplicate


@pytest.mark.parametrize(
    "nums, expected",
    [
        pytest.param([1, 2, 3, 1], True, id="example_1"),
        pytest.param([1, 2, 3, 4], False, id="example_2"),
        pytest.param([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True, id="example_3"),
        # --- small lists ---
        pytest.param([7], False, id="single"),
        pytest.param([7, 7], True, id="two_equal"),
        pytest.param([7, 8], False, id="two_different"),
        # --- position of the duplicate ---
        pytest.param([5, 5, 1, 2, 3], True, id="duplicate_at_start"),
        pytest.param([1, 2, 3, 5, 5], True, id="duplicate_at_end"),
        pytest.param([5, 1, 2, 3, 5], True, id="duplicate_first_and_last"),
        pytest.param([4, 1, 3, 1, 2], True, id="duplicate_not_adjacent"),
        # --- zero and negatives ---
        pytest.param([0, 1, 0], True, id="zero_duplicated"),
        pytest.param([-1, 1], False, id="opposite_signs"),
        pytest.param([-3, 2, -3], True, id="negative_duplicated"),
        pytest.param([-(10**9), 10**9], False, id="extreme_values"),
        # --- unsorted, all distinct ---
        pytest.param([9, 2, 7, 4, 1], False, id="unsorted_distinct"),
        # --- large lists (max length 10^5) ---
        pytest.param(list(range(100_000)), False, id="large_distinct"),
        pytest.param(list(range(99_999)) + [0], True, id="large_duplicate_at_end"),
    ],
)
def test_contains_duplicate(nums, expected):
    assert contains_duplicate(nums) is expected
