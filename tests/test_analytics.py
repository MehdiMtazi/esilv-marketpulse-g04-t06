import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_calculate_relative_performance_nominal():
    assert calculate_relative_performance(6.0, 2.0) == 4.0


def test_calculate_period_return_known_value():
    prices = [{"close": 100.0}, {"close": 106.48}]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_base_100_single_row():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}]
    assert calculate_base_100(prices) == [{"date": "2026-09-01", "ticker": "AAPL", "value": 100.0}]


def test_align_series_no_common_dates():
    instrument = [{"date": "2026-09-01", "close": 1.0}]
    benchmark = [{"date": "2026-09-02", "close": 1.0}]
    assert align_series(instrument, benchmark) == ([], [])


def test_calculate_average_close():
    prices = [{"close": 100.0}, {"close": 200.0}]
    assert calculate_average_close(prices) == 150.0


def test_calculate_average_close_empty():
    assert calculate_average_close([]) == 0.0


def test_broken_intentional():
    assert calculate_relative_performance(6.0, 2.0) == 999.0
