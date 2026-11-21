# loader.py
# Reads a CSV file and returns its rows as a list of dictionaries.

import csv
import os


def load_csv(file_path):
    """Load a CSV file. Return (header_list, list_of_row_dicts).
    Return (None, None) if the file cannot be opened."""
    if not os.path.exists(file_path):
        return None, None
    try:
        with open(file_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            header = reader.fieldnames
            rows = [row for row in reader]
        return header, rows
    except Exception as e:
        print("Error while reading file:", e)
        return None, None


def count_rows(rows):
    """Return the number of rows."""
    if rows is None:
        return 0
    return len(rows)