# cleaner.py
# Cleans the raw rows: fills missing values, removes duplicates,
# flags outliers and fixes date/time formats.

import statistics
import config


def _median_of(rows, field):
    values = []
    for row in rows:
        val = row.get(field, "").strip()
        if val != "" and val != "-1":
            try:
                values.append(float(val))
            except ValueError:
                pass
    if not values:
        return 0
    return statistics.median(values)


def fill_missing(rows):
    medians = {}
    for field in config.NUMERIC_FIELDS:
        medians[field] = _median_of(rows, field)
    for row in rows:
        for field in config.NUMERIC_FIELDS:
            val = row.get(field, "").strip()
            if val == "" or val == "-1":
                m = medians[field]
                if m == int(m):
                    m = int(m)
                row[field] = str(m)
        for field in config.TEXT_FIELDS:
            val = row.get(field, "").strip()
            if val == "":
                row[field] = "Unknown"
    return rows


def remove_duplicates(rows):
    seen = set()
    clean = []
    removed = 0
    for row in rows:
        key = tuple(sorted(row.items()))
        if key in seen:
            removed += 1
        else:
            seen.add(key)
            clean.append(row)
    return clean, removed


def flag_outliers(rows):
    for row in rows:
        outlier = "no"
        try:
            speed = float(row.get("speed_limit", 0))
            if speed < 20 or speed > 70:
                outlier = "yes"
        except ValueError:
            pass
        try:
            cas = float(row.get("number_of_casualties", 0))
            if cas > 5:
                outlier = "yes"
        except ValueError:
            pass
        row["Outlier"] = outlier
    return rows


def normalise_dates(rows):
    for row in rows:
        d = row.get("Date", "").strip()
        if "/" in d:
            parts = d.split("/")
            if len(parts) == 3:
                day, month, year = parts
                row["Date"] = "%s-%s-%s" % (year, month.zfill(2), day.zfill(2))
        t = row.get("Time", "").strip()
        if ":" in t:
            parts = t.split(":")
            if len(parts) == 2:
                row["Time"] = "%s:%s" % (parts[0].zfill(2), parts[1].zfill(2))
    return rows


def _row_has_invalid_number(row):
    """Return True if a numeric field has a non-blank, non-numeric value."""
    for field in config.NUMERIC_FIELDS:
        val = row.get(field, "").strip()
        if val != "" and val != "-1":
            try:
                float(val)
            except ValueError:
                return True
    return False


def clean(rows):
    # skip rows with invalid (non-numeric) values in numeric fields
    invalid = 0
    valid_rows = []
    for row in rows:
        if _row_has_invalid_number(row):
            invalid += 1
        else:
            valid_rows.append(row)
    rows = valid_rows

    rows = fill_missing(rows)
    rows = normalise_dates(rows)
    rows, removed = remove_duplicates(rows)
    rows = flag_outliers(rows)
    return rows, removed, invalid
