# Futures and Forwards Carry Roll Analysis

Analyze futures and forward contract carry/roll in the context of fixed-income portfolio management and relative value positioning.

## MVP Features
- Carry and roll decomposition
- Contract vs spot/forward basis summary
- Simple hedge indicator for portfolio use
- CLI workflow, tests, sample data, and notebook

## Quickstart
1. `poetry install`
2. `poetry run carrytool analyze --contracts data/sample/contracts.csv --market data/sample/market_data.csv --output outputs/carry_roll_report.csv`
