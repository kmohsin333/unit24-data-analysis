# Road Accident Analysis Tool (LO3)

A simple command-line tool that loads a UK road-accident CSV file, cleans it,
stores it in a SQLite database and answers four analysis questions.

## Requirements
- Python 3 (no extra libraries needed - only the standard library)

## How to run
1. Open a terminal in this folder.
2. (Optional) Put the real data file at `data/stats19_2024.csv`.
   For a quick demo use the sample file `data/sample_10_rows.csv`.
3. Run:
   ```
   python main.py
   ```
4. Choose from the menu:
   - 1: Load and clean the data
   - 2: Run the analysis (questions 1 to 4)
   - 3: Show the data dictionary
   - 4: Exit

## Files
- `config.py` - all settings in one place
- `loader.py` - reads the CSV file
- `cleaner.py` - fills missing values, removes duplicates, flags outliers, fixes formats
- `database.py` - stores data in SQLite and runs the SQL queries
- `analysis.py` - extra maths (regression) and printing helpers
- `main.py` - menu and program flow
- `data/` - CSV files
- `output/` - result files
- `tool.log` - log of every action and error

## Two languages
The tool uses Python (general-purpose) and SQL (data analysis).
Python handles loading, cleaning, the menu, charts and logging.
SQL handles counting, averaging, grouping and sorting inside SQLite.
The link is Python's built-in `sqlite3` module: Python sends a SQL query,
SQLite runs it and returns the rows, Python formats them.

## Getting the real dataset
Download from data.gov.uk (UK road safety data, STATS19), save as
`data/stats19_2024.csv`. See LO1/LO2 for details.
