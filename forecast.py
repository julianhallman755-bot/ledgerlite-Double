"""Cash-runway forecast from a transaction history, using weekday averages."""
from collections import defaultdict
from datetime import date, timedelta


def daily_net(transactions):
    """transactions: iterable of (date, amount). Returns a gap-free {date: net}."""
    totals = defaultdict(float)
    for day, amount in transactions:
        totals[day] += amount
    if not totals:
        raise ValueError("no transactions")
    start, end = min(totals), max(totals)
    return {start + timedelta(i): totals.get(start + timedelta(i), 0.0)
            for i in range((end - start).days + 1)}


def forecast(transactions, balance, days=90, delayed_income=0.0, extra_monthly_cost=0.0):
    """Return [(date, projected_balance)].

    delayed_income: fraction (0-1) of expected inflow that does not arrive.
    extra_monthly_cost: new spending, such as a hire.
    """
    history = list(transactions)
    last = max(daily_net(history))
    inflow = daily_net((d, max(a, 0)) for d, a in history)
    outflow = daily_net((d, min(a, 0)) for d, a in history)
    by_weekday = defaultdict(list)
    for day in inflow:
        by_weekday[day.weekday()].append((inflow[day], outflow[day]))

    result = []
    for i in range(1, days + 1):
        day = last + timedelta(i)
        samples = by_weekday.get(day.weekday(), [])
        if samples:
            money_in = sum(s[0] for s in samples) / len(samples)
            money_out = sum(s[1] for s in samples) / len(samples)
            balance += money_in * (1 - delayed_income) + money_out
        balance -= extra_monthly_cost * 12 / 365
        result.append((day, round(balance, 2)))
    return result


def runway_days(projection):
    """Days until the balance drops below zero, or None if it stays positive."""
    return next((i for i, (_, b) in enumerate(projection, 1) if b < 0), None)
