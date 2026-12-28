# Cash-Flow Runway Monitor

Projects a small business's cash balance 90 days ahead and compares scenarios.

## Run
    python run.py                              # synthetic data
    python run.py transactions.csv --balance 20000
    pip install -r requirements.txt
    pytest

## Method
Each future day uses the average inflow and outflow for that weekday. It is a
simple, explainable baseline.

## Limitations and next steps
Monthly items such as rent are spread across weekdays. No bank API connection,
and accuracy has not been backtested.
