"""Usage: python run.py [file.csv] [--balance N]   (CSV columns: date,amount)"""
import argparse
import csv
import random
from datetime import date, timedelta

from cashflow.forecast import forecast, runway_days


def sample(days=180, seed=7):
    rng = random.Random(seed)
    for i in range(days):
        day = date(2026, 1, 1) + timedelta(i)
        if day.weekday() < 5:
            yield day, round(rng.uniform(200, 900), 2)
        yield day, -round(rng.uniform(150, 500), 2)
        if day.day == 1:
            yield day, -6000.0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="?")
    parser.add_argument("--balance", type=float, default=15000)
    args = parser.parse_args()
    if args.csv:
        with open(args.csv, newline="") as f:
            data = [(date.fromisoformat(r["date"]), float(r["amount"])) for r in csv.DictReader(f)]
    else:
        print("Using synthetic data")
        data = list(sample())

    scenarios = {"base": {}, "20% of income late": {"delayed_income": 0.2},
                 "new hire ($4,000/month)": {"extra_monthly_cost": 4000}}
    for name, options in scenarios.items():
        projection = forecast(data, args.balance, **options)
        runway = runway_days(projection)
        status = f"runs out in {runway} days" if runway else "stays positive"
        print(f"{name:26} day-90 balance {projection[-1][1]:>11,.2f}  {status}")


if __name__ == "__main__":
    main()
