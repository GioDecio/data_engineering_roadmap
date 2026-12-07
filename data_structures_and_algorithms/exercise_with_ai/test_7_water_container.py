import pytest
from _7_water_container import most_water_container


@pytest.mark.parametrize(
    "heights, expected",
    [
        pytest.param([1, 8, 6, 2, 5, 4, 8, 3, 7], 49, id="example_1"),
        pytest.param([1, 1], 1, id="example_2"),
        pytest.param([3, 1, 2], 4, id="short_middle_line"),
        pytest.param([0, 0], 0, id="all_zeros"),
        pytest.param([0, 5], 0, id="one_zero"),
        pytest.param([4, 3, 2, 1, 4], 16, id="first_and_last"),
        pytest.param([1, 100, 100, 1], 100, id="adjacent_in_middle"),
        pytest.param([1, 2, 3, 4, 5], 6, id="increasing"),
        pytest.param([5, 4, 3, 2, 1], 6, id="decreasing"),
        pytest.param([2, 3, 4, 5, 18, 17, 6], 17, id="tall_pair_off_centre"),
        pytest.param([2, 9, 1, 1, 9, 2], 27, id="inner_pair_wins"),
        pytest.param([10_000] * 100_000, 999_990_000, id="max_length"),
    ],
)
def test_most_water_container(heights, expected):
    assert most_water_container(heights) == expected


def test_input_is_not_modified():
    heights = [3, 1, 2]
    most_water_container(heights)
    assert heights == [3, 1, 2]
