# Personal Expenses Analysis.

## Description
This project analyzes personal expense data using Python and pandas.
The goal is to understand how spending behavior changes across
days of the week and different types of expenses.

## Data
Input data is stored in `myExpenses1.csv` and contains the following columns:

- Date
- Time
- Item
- Amount
- day (day of the week)

During data preparation, an additional column `ExpenseType`
is created based on the item description:
Food, Drink, Util, Other.

## What the Project Does
The analysis focuses on:
- counting how many expenses happen on each day
- calculating average spending per day
- analyzing spending by day and expense type
- comparing frequency vs average cost of expenses

## How to Run
Run the main analysis script:

## Key Findings

- Wednesday has the highest number of transactions but relatively low average spending.
- Tuesday has fewer transactions but a higher average expense.
- Sunday has the highest average spending, suggesting rare but expensive purchases.

## Technologies

- Python
- Pandas