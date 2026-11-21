# analysis.py
# Python-side analysis: simple statistics and printing helpers.
# SQL does the counting; Python does the extra maths and the display.

import statistics


def print_table(columns, rows):
    """Print a simple text table to the console."""
    if not rows:
        print("  (no data)")
        return
    # work out column widths
    widths = [len(str(c)) for c in columns]
    for row in rows:
        for i, val in enumerate(row):
            widths[i] = max(widths[i], len(str(val)))
    # header
    header = "  " + " | ".join(str(c).ljust(widths[i]) for i, c in enumerate(columns))
    print(header)
    print("  " + "-+-".join("-" * w for w in widths))
    for row in rows:
        print("  " + " | ".join(str(v).ljust(widths[i]) for i, v in enumerate(row)))


def average(values):
    """Simple average. Returns 0 if empty."""
    if not values:
        return 0
    return sum(values) / len(values)


def std_dev(values):
    """Sample standard deviation. Returns 0 if fewer than 2 values."""
    if len(values) < 2:
        return 0
    return statistics.stdev(values)


def linear_regression(xs, ys):
    """Simple linear regression: y = a + b*x. Returns (a, b)."""
    n = len(xs)
    if n == 0:
        return 0, 0
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    top = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    bot = sum((x - mean_x) ** 2 for x in xs)
    if bot == 0:
        return mean_y, 0
    b = top / bot
    a = mean_y - b * mean_x
    return a, b


DAY_NAMES = {1: "Sunday", 2: "Monday", 3: "Tuesday", 4: "Wednesday",
             5: "Thursday", 6: "Friday", 7: "Saturday"}


def day_name(n):
    """Turn a STATS19 day number (1=Sunday) into a name."""
    try:
        return DAY_NAMES.get(int(n), str(n))
    except (ValueError, TypeError):
        return str(n)


def bar_chart(labels, values, width=25):
    """Print a simple text bar chart."""
    if not values:
        print("  (no data)")
        return
    maxv = max(values)
    if maxv == 0:
        maxv = 1
    for label, v in zip(labels, values):
        bar = "#" * int((v / maxv) * width)
        print("  %-26s | %s %g" % (str(label), bar, v))


def chi_square(observed):
    """Chi-square test for a 2-way table given as a dict of counts.
    observed: dict mapping (row, col) -> count.
    Returns the chi-square value (simple version)."""
    rows = sorted(set(r for r, c in observed))
    cols = sorted(set(c for r, c in observed))
    row_totals = {r: sum(observed.get((r, c), 0) for c in cols) for r in rows}
    col_totals = {c: sum(observed.get((r, c), 0) for r in rows) for c in cols}
    total = sum(observed.values())
    if total == 0:
        return 0
    chi2 = 0
    for r in rows:
        for c in cols:
            expected = row_totals[r] * col_totals[c] / total
            if expected > 0:
                diff = observed.get((r, c), 0) - expected
                chi2 += (diff * diff) / expected
    return chi2
