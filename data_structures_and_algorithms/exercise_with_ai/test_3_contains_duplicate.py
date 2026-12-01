import pytest
from _3_contains_duplicate import contains_duplicate


@pytest.mark.parametrize(
    "nums, expected",
    [
        pytest.param([1, 2, 3, 1], True, id="example_first_and_last"),
        pytest.param([1, 2, 3, 4], False, id="example_all_distinct"),
        pytest.param([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True, id="example_many_repeats"),
        pytest.param([7], False, id="single_element"),
        pytest.param([5, 5], True, id="adjacent_pair"),
        pytest.param([-1, 0, 1, -1], True, id="negative_duplicate"),
        pytest.param([-1, 1], False, id="same_absolute_value_not_duplicate"),
        pytest.param(list(range(10**5)), False, id="large_all_distinct"),
    ],
)
def test_contains_duplicate(nums, expected):
    assert contains_duplicate(nums) == expected
