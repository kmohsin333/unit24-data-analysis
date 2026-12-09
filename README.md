# Road Accident Analysis Tool (LO3)

This is a simple command-line tool for the Unit 24 project. It reads a UK road-accident CSV file, cleans the data, stores it in a SQLite database and answers four questions using SQL and Python.

## What you need

Python 3. No extra libraries are needed because the tool only uses the standard library.

## Using the tool

Open a terminal in the project folder and start main.py with Python. The tool loads and cleans the data by itself, then shows a menu. Pick a number from 1 to 6 and press Enter.

The menu offers the four analysis questions, a way to view the data dictionary, and an option to exit. Results appear in the terminal as tables and simple bar charts.

## The data

The real data file should be saved in the data folder as stats19_2024.csv. It can be downloaded from data.gov.uk under UK road safety data (STATS19, 2024). A small sample file is included and is used automatically when the real file is not present. The sample has only ten rows, so the results are small; with the real file, the results cover the whole data set.

## How the two languages work together

Python handles loading, cleaning, the menu, logging and display. SQL handles counting, averaging, grouping and sorting inside SQLite. The link between them is Python's built-in sqlite3 module: Python sends a query, SQLite returns the rows, and Python prints them as tables and charts.

## Folder contents

The Python files are main.py, config.py, loader.py, cleaner.py, database.py and analysis.py. Configurable settings are kept in config.py. The data folder holds the CSV files, and the output folder holds the saved run and test results. The development report is in development_report.docx, and the Git history is in the commit history files.

The other learning outcomes are in the LO1, LO2 and LO4 folders at the top level of this repository.
