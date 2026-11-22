# Unit 24 – Advanced Programming for Data Analysis
## LO3: Development Report

**Student name:** ____________________  **Student ID:** ______________
**Unit:** Unit 24: Advanced Programming for Data Analysis (H/618/5723)
**Learning outcome:** LO3 – Develop a software tool to analyse a large data set

---

## Introduction

This report describes how the road accident analysis tool was built. The tool was developed in Python with SQL (via SQLite), following the LO2 design. It runs from the command line and answers four questions about a UK road-accident data set.

## Main stages of development

1. **Project structure and configuration.** I created the folder layout and a single `config.py` file holding all settings (file paths, numeric and text fields). Keeping settings in one place makes the tool easy to change later.
2. **CSV loader.** `loader.py` reads the CSV with Python's `csv` module and returns rows as dictionaries. It reports a clear error if the file is missing.
3. **Cleaning.** `cleaner.py` fills missing numbers with the column median, fills missing text with "Unknown", removes exact duplicates using a Python set, flags outliers and normalises dates and times.
4. **Storage.** `database.py` creates a SQLite table from the CSV header and inserts the clean rows. It also holds the SQL queries for the four questions.
5. **Analysis and display.** `analysis.py` adds the extra maths (linear regression) and prints simple text tables, summaries and text bar charts. `main.py` loads and cleans the data automatically on startup and then offers a menu of the four questions.
6. **Testing.** I ran the tool on the sample file, an empty file, a one-row file and a wrong file name to check error handling.

## Changes from the original design

The design (LO2) mentioned charts as PNG files. To keep the tool simple and runnable without extra libraries, I replaced charts with text tables printed in the console. The results are the same; only the display changed. I also kept all cleaning rules exactly as designed (median, "Unknown", set-based dedup, outlier flags, date normalisation).

## Problems met and how they were solved

- **Missing file.** The first version crashed when the file did not exist. I added a check in `loader.load_csv` that returns `None` and prints a clear message, which `main.py` handles gracefully.
- **Empty data set.** Running the analysis on an empty database caused a divide-by-zero in the linear regression. I added a guard so it returns 0 when there are no values.
- **Duplicate header columns.** SQLite did not like some column names, so I added a helper that replaces unsafe characters with underscores.
- **Mixed date formats.** The sample file used both `YYYY-MM-DD` and `DD/MM/YYYY`. The cleaner now tries both and converts to one format.

## Two languages working together

The tool uses Python (general-purpose) and SQL (data analysis). Python handles loading, cleaning, the menu, logging and display. SQL handles counting, averaging, grouping and sorting inside SQLite. The link is Python's built-in `sqlite3` module: Python sends a SQL string, SQLite runs it and returns the rows as a list, and Python formats them. No separate server is needed.

## Good coding practice

The code follows the LO1 practice: meaningful names (`load_csv`, `fill_missing`), small single-action functions, comments on every function, local variables declared close to use, short lines, and all settings grouped in `config.py`. Global variables are documented there.

## Evidence of version control

Git was used throughout. There are five commits, one per stage (structure/loader, cleaner, database, analysis/menu, README and sample data). The commit history is saved in `commit_history.txt`.

## Annotated output

The file `output/run_output.txt` shows a full run on the real STATS19 data set (2024): 100,927 rows loaded, 0 duplicates removed, 100,927 clean rows saved, then the four analysis results printed as tables and text bar charts. For example, Q1 shows 79,601 accidents in fine weather and 12,328 in rain; Q2 shows single carriageways account for 73,618 accidents and 93,099 casualties; Q3 shows most accidents (50,260) at 30 mph; Q4 shows Friday is the busiest day (16,444 accidents). This confirms the tool works end to end on the full data set.

## Bibliography (Harvard)

- Clarke, J. (2020) *Software Developer*. BCS.
- Martin, R. C. (2017) *Clean Architecture*. London: Pearson, Addison-Wesley.
- Python Software Foundation (2024) *csv module*. Available at: https://docs.python.org/3/library/csv.html (Accessed: 22 November 2026).
- Python Software Foundation (2024) *sqlite3 module*. Available at: https://docs.python.org/3/library/sqlite3.html (Accessed: 22 November 2026).
- UK Government (2024) *Road Safety Data (STATS19)*. data.gov.uk. Available at: https://data.gov.uk/dataset/road-accidents-safety-data (Accessed: 22 November 2026).

---

## Cover sheet (declaration of authenticity)

I confirm that this work is my own and that all sources have been fully acknowledged.

Student name: ______________________  Student ID: ______________
Signature: ______________________  Date: ______________
