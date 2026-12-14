import random

import pytest
from _7_water_container import most_water_container, most_water_container_redo


@pytest.mark.parametrize(
    "func",
    [
        pytest.param(most_water_container, id="first"),
        pytest.param(most_water_container_redo, id="redo"),
    ],
)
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
        pytest.param([3, 7], 3, id="two_lines_different"),
        pytest.param([3, 3, 3, 3], 9, id="all_equal"),
        pytest.param([4, 0, 0, 4], 12, id="zeros_in_middle"),
        pytest.param([1, 1, 100, 1, 1], 4, id="single_spike_does_not_help"),
        pytest.param([5, 1, 1, 1, 1, 1, 1, 5], 35, id="wide_beats_tall"),
        pytest.param([2, 8, 3, 8, 2], 16, id="equal_ends_inner_wins"),
        pytest.param([1, 2, 4, 3], 4, id="best_not_touching_ends"),
        pytest.param([10_000] * 100_000, 999_990_000, id="max_length"),
    ],
)
def test_most_water_container(func, heights, expected):
    assert func(heights) == expected


def brute_force(heights):
    return max(
        (j - i) * min(heights[i], heights[j])
        for i in range(len(heights))
        for j in range(i + 1, len(heights))
    )


@pytest.mark.parametrize(
    "func",
    [
        pytest.param(most_water_container, id="first"),
        pytest.param(most_water_container_redo, id="redo"),
    ],
)
@pytest.mark.parametrize("seed", range(20))
def test_matches_brute_force(func, seed):
    rng = random.Random(seed)
    heights = [rng.randint(0, 20) for _ in range(rng.randint(2, 12))]
    assert func(heights) == brute_force(heights)


@pytest.mark.parametrize(
    "func",
    [
        pytest.param(most_water_container, id="first"),
        pytest.param(most_water_container_redo, id="redo"),
    ],
)
def test_input_is_not_modified(func):
    heights = [3, 1, 2]
    func(heights)
    assert heights == [3, 1, 2]
