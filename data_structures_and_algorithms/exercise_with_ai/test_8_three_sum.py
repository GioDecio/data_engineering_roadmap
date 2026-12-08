import pytest
from _8_three_sum import three_sum


def normalise(triplets):
    """Ignore the order of the triplets and inside them, but keep duplicates."""
    return sorted(sorted(triplet) for triplet in triplets)


@pytest.mark.parametrize(
    "nums, expected",
    [
        pytest.param([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]], id="example_1"),
        pytest.param([0, 1, 1], [], id="example_2"),
        pytest.param([0, 0, 0], [[0, 0, 0]], id="example_3"),
        pytest.param([1, 2, 3], [], id="all_positive"),
        pytest.param([-3, -2, -1], [], id="all_negative"),
        pytest.param([2, -3, 1], [[-3, 1, 2]], id="unsorted_input"),
        pytest.param([0, 0, 0, 0, 0], [[0, 0, 0]], id="many_zeros"),
        pytest.param([-1, 2, -1, -1, 2], [[-1, -1, 2]], id="repeated_triplet"),
        pytest.param(
            [-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]], id="same_first_number"
        ),
        pytest.param([-4, 1, 2], [], id="no_element_reused"),
        pytest.param([0] * 3000, [[0, 0, 0]], id="max_length"),
    ],
)
def test_three_sum(nums, expected):
    assert normalise(three_sum(nums)) == expected


def test_input_is_not_modified():
    nums = [-1, 0, 1, 2, -1, -4]
    three_sum(nums)
    assert nums == [-1, 0, 1, 2, -1, -4]
