# Unit 24 – Advanced Programming for Data Analysis
## LO3: Development Report

**Student name:** ____________________  **Student ID:** ______________
**Unit:** Unit 24: Advanced Programming for Data Analysis (H/618/5723)
**Learning outcome:** LO3 – Develop a software tool to analyse a large data set

---

## Introduction

This report describes how the road accident analysis tool was built. The tool was developed in Python with SQL through SQLite, following the LO2 design. It runs from the command line and answers four questions about a large UK road-accident data set.

## Main stages of development

The work was saved in small Git commits, one per stage, so progress could be tracked and reversed if needed.

**Stage 1 – Project structure and configuration.** I created the folder layout and a single `config.py` holding all settings: file paths, lists of numeric and text fields, and decoding maps for coded values such as weather and road type.

**Stage 2 – CSV loader.** `loader.py` reads the CSV using Python's built-in `csv` module and returns rows as dictionaries. It checks whether the file exists first, so a missing file produces a clear message instead of a crash.

**Stage 3 – Cleaning.** `cleaner.py` fills missing numbers with the column median, fills missing text with "Unknown", removes exact duplicate rows using a Python set, flags unusual values such as extreme speed limits, and converts dates and times into one standard format.

**Stage 4 – Storage and SQL.** `database.py` creates a SQLite table from the CSV header and inserts the cleaned rows. It also holds the SQL queries that answer the four questions. SQL does the counting, averaging, grouping and sorting, while Python handles everything else.

**Stage 5 – Analysis and display.** `analysis.py` adds the extra maths, including linear regression and text bar charts, and prints simple tables. `main.py` loads and cleans the data automatically when the tool starts, then shows a menu of the four questions.

**Stage 6 – Testing and evidence.** I ran the tool on the real data set and on several small test files. Results were captured in `output/run_output.txt` and `output/test_results.txt`. A README file was written with clear run instructions.

## Changes from the original design

The LO2 design mentioned charts saved as PNG files. To keep the tool simple and runnable without extra libraries, I replaced graphical charts with text tables and text bar charts printed in the console. The results are the same; only the way they are shown changed. All the cleaning rules from the design were kept exactly as planned: median for missing numbers, "Unknown" for missing text, set-based removal of duplicates, flagging of outliers, and normalisation of dates and times. The two-language design (Python plus SQL through SQLite) was also kept unchanged.

## Problems met and how they were solved

**Missing file.** The first version crashed when the file did not exist. I added a check in `loader.load_csv` that returns `None` and prints a clear message, which `main.py` handles gracefully.

**Empty data set.** Running the analysis on an empty database caused a divide-by-zero error in the linear regression. I added a guard so the function returns zero when there are no values.

**Column names.** SQLite did not accept some column names from the real STATS19 file, and the real file uses snake_case names such as `speed_limit` while my sample used title case. I added a helper that replaces unsafe characters with underscores, and aligned all field names with the real data set.

**Invalid data and missing columns.** A row with text such as "abc" in a number column made the analysis crash, so I added a check that skips such rows and counts them. If a CSV is missing a column the tool needs (for example `weather_conditions`), the tool now prints a clear error and stops.

**Mixed date formats and coded values.** The data used both day/month/year and year-month-day, and uses numbers (1, 2, 3 ...) for weather, road type and severity. The cleaner now tries both date formats and converts everything to year-month-day, and I added decoding maps in `config.py` so the output shows readable names such as "Fine, no high winds" instead of "1".

## Two languages working together

The tool uses two languages, as required. Python is the general-purpose language and SQL is the data analysis language. Python handles loading the file, cleaning the data, running the menu, logging and displaying results. SQL handles counting, averaging, grouping and sorting inside the SQLite database.

The two parts are linked by Python's built-in `sqlite3` module. Python opens the database file, sends a SQL query as a text string, and receives the results as a list of rows. No separate database server is needed, which makes the tool easy to install on any computer. User input is passed to queries as separate values (parameters), so it cannot change the query itself. Python catches errors from either side and writes them to the log.

## Good coding practice

The code follows the practice identified in LO1. Meaningful names are used for variables, constants and functions, such as `load_csv` and `fill_missing`. Each function does one small job and takes few parameters. Comments explain what each function does, and local variables are declared close to where they are used. All configurable settings are grouped together at the top of `config.py`, so they are easy to find and change.

## Evidence of version control

Git was used throughout development. Work was saved in small commits, one per stage: project structure and loader, cleaner, database, analysis and menu, README and sample data, development report, and later fixes for clearer output and the full data set. The commit history is saved in `commit_history.txt` and `commit_history_full.txt` as evidence.

## Screenshots of the tool running

The following screenshots show the tool running on the full 2024 data set (100,927 collisions). Each screenshot is annotated to explain the key parts of the output.

![Screenshot 1 - Startup and menu](E:\Screenshots\ss LO3 1.png)

![Screenshot 2 - Q1 results with bar chart](E:\Screenshots\ss LO3 3.png)

![Screenshot 3 - Q2 and Q3 results](E:\Screenshots\ss LO3 4.png)

![Screenshot 4 - Q4 results and exit](E:\Screenshots\SS LO3 5.png)

Error handling is evidenced by the test results in output/test_results.txt (Tests 2 and 9).

## Bibliography (Harvard)

- Clarke, J. (2020) *Software Developer*. BCS.
- Martin, R. C. (2017) *Clean Architecture*. London: Pearson, Addison-Wesley.
- Python Software Foundation (2024) *csv module*. Available at: https://docs.python.org/3/library/csv.html (Accessed: 27 November 2026).
- Python Software Foundation (2024) *sqlite3 module*. Available at: https://docs.python.org/3/library/sqlite3.html (Accessed: 27 November 2026).
- UK Government (2024) *Road Safety Data (STATS19)*. data.gov.uk. Available at: https://data.gov.uk/dataset/road-accidents-safety-data (Accessed: 27 November 2026).

---

## Cover sheet (declaration of authenticity)

I confirm that this work is my own and that all sources have been fully acknowledged.

Student name: ______________________  Student ID: ______________
Signature: ______________________  Date: ______________
