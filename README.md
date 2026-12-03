# Road Accident Analysis Tool (LO3)

A simple command-line tool that loads a UK road-accident CSV file, cleans it,
stores it in a SQLite database and answers four analysis questions.

## Requirements
- Python 3 (no extra libraries needed - only the standard library)

## How to run
1. Open a terminal in this folder.
2. (Optional) Put the real data file at `data/stats19_2024.csv`.
   For a quick demo the sample file `data/sample_10_rows.csv` is used automatically.
3. Run:
   ```
   python main.py
   ```
4. The tool loads and cleans the data on startup and prints "Data cleaned and ready".
   Then choose from the menu:
   - 1: Q1 - Accident severity by weather
   - 2: Q2 - Casualties by road type
   - 3: Q3 - Speed limit vs severity
   - 4: Q4 - Peak times and days
   - 5: Show the data dictionary
   - 6: Exit

## Note on the data set
The tool analyses ALL rows of whatever file is loaded. The sample file has only
10 rows (9 after removing a duplicate), so the demo results are small. With the
real stats19_2024.csv (tens of thousands of rows) every result reflects the whole
data set. No code change is needed.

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

## Repository contents
The root of this repository holds the LO3 tool and development report.
The folders `LO1/`, `LO2/` and `LO4/` hold the reports, design and testing
deliverables for the other learning outcomes.
