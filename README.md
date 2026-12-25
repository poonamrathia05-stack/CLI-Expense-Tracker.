# CLI Expense Tracker

A beginner-friendly Python command-line application to record daily expenses, organize spending by category, and save all records in a local CSV file.

## Features

- Add an expense with date, amount, category, and description.
- Automatically use today's date when no date is entered.
- View all saved expenses.
- View category-wise spending and total spending.
- Store data locally in `expenses.csv` (no database or external package required).
- Validate dates, amounts, and category selections.

## Requirements

- Python 3.8 or later
- No third-party libraries required.

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

5. Follow the menu displayed in the terminal.

## Data Storage

The program automatically creates `expenses.csv` the first time it runs. The file stores:

| Date | Amount | Category | Description |
|---|---:|---|---|
| 2026-12-25 | 120.00 | Food | Lunch |

You can open this CSV file in Excel, Google Sheets, or a text editor.

## Project Structure

```text
CLI_Expense_Tracker/
├── main.py
├── README.md
└── .gitignore
```

## Future Improvements

- Edit or delete an expense.
- Filter expenses by date or month.
- Set monthly budgets and show alerts.
- Export reports.

## Author

Add your name here.
