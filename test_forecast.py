from datetime import date, timedelta

import pytest

from cashflow.forecast import daily_net, forecast, runway_days

SPEND = [(date(2026, 1, 1) + timedelta(i), -10.0) for i in range(28)]


def test_gaps_are_filled():
    days = daily_net([(date(2026, 1, 1), 5), (date(2026, 1, 3), 5)])
    assert days[date(2026, 1, 2)] == 0


def test_runway():
    projection = forecast(SPEND, balance=55)
    assert runway_days(projection) == 6


def test_scenarios_reduce_balance():
    data = SPEND + [(d, 20.0) for d, _ in SPEND]
    base = forecast(data, 100)[-1][1]
    assert forecast(data, 100, delayed_income=0.5)[-1][1] < base
    assert forecast(data, 100, extra_monthly_cost=300)[-1][1] < base


def test_empty_history():
    with pytest.raises(ValueError):
        forecast([], 0)
