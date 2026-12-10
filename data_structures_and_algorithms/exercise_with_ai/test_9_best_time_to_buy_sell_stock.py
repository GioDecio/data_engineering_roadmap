import pytest
from _9_best_time_to_buy_sell_stock import max_profit, max_profit_see_window


@pytest.mark.parametrize("func", [max_profit, max_profit_see_window])
@pytest.mark.parametrize(
    "prices, expected",
    [
        pytest.param([7, 1, 5, 3, 6, 4], 5, id="example_1"),
        pytest.param([7, 6, 4, 3, 1], 0, id="example_2_always_falling"),
        pytest.param([5], 0, id="single_day"),
        pytest.param([1, 2], 1, id="two_days_gain"),
        pytest.param([2, 1], 0, id="two_days_loss"),
        pytest.param([3, 3, 3], 0, id="flat"),
        pytest.param([1, 2, 3, 4, 5], 4, id="always_rising"),
        pytest.param([3, 2, 6, 5, 0, 3], 4, id="lowest_comes_too_late"),
        pytest.param([2, 4, 1], 2, id="min_after_the_peak"),
        pytest.param([9, 1, 4, 2, 8], 7, id="best_buy_is_not_first_price"),
        pytest.param([0, 10_000], 10_000, id="extreme_values"),
        pytest.param([3, 5, 4, 1, 100], 99, id="min_late_big_jump"),
        pytest.param([3, 5, 4, 1, 2, 100], 99, id="min_late_then_small_rise"),
        pytest.param(list(range(100_000, 0, -1)), 0, id="max_length_falling"),
    ],
)
def test_max_profit(func, prices, expected):
    assert func(prices) == expected


@pytest.mark.parametrize("func", [max_profit, max_profit_see_window])
def test_input_is_not_modified(func):
    prices = [7, 1, 5, 3, 6, 4]
    func(prices)
    assert prices == [7, 1, 5, 3, 6, 4]
