# main.py
# Entry point for the road accident analysis tool.
# Run with:  python main.py

import os
import sys
import logging
import sqlite3

import config
import loader
import cleaner
import database
import analysis


def setup_logging():
    """Set up the log file."""
    logging.basicConfig(
        filename=config.LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def load_and_clean(file_path):
    """Load a CSV, clean it, store it in SQLite. Return (header, rows, removed)."""
    logging.info("Loading file: %s" % file_path)
    header, rows = loader.load_csv(file_path)
    if header is None:
        logging.error("File not found or could not be read: %s" % file_path)
        print("Error: file not found:", file_path)
        return None, None, 0

    # check that the required columns are present
    missing_cols = [c for c in (config.NUMERIC_FIELDS + config.TEXT_FIELDS)
                    if c not in header]
    if missing_cols:
        msg = "Missing required column(s): %s" % ", ".join(missing_cols)
        print("Error:", msg)
        logging.error(msg)
        return None, None, 0

    print("Loaded %d rows." % len(rows))
    logging.info("Loaded %d rows." % len(rows))

    rows, removed, invalid = cleaner.clean(rows)
    if invalid:
        print("Skipped %d row(s) with invalid (non-numeric) data." % invalid)
        logging.warning("Skipped %d row(s) with invalid data." % invalid)
    print("Removed %d duplicate rows." % removed)
    logging.info("Removed %d duplicate rows." % removed)

    # store in SQLite
    if os.path.exists(config.DB_PATH):
        os.remove(config.DB_PATH)
    conn = sqlite3.connect(config.DB_PATH)
    database.create_table(conn, header)
    database.insert_rows(conn, header, rows)
    conn.close()
    print("Saved %d clean rows to the database." % len(rows))
    logging.info("Saved %d clean rows to the database." % len(rows))

    return header, rows, removed


def run_one_question(n):
    """Run a single analysis question (1 to 4) with easy-to-read output."""
    if not os.path.exists(config.DB_PATH):
        print("No database found. Please restart the tool.")
        return

    conn = sqlite3.connect(config.DB_PATH)

    if n == 1:
        print("\n--- Q1: Accident severity by weather condition ---")
        cols, rows = database.q1_weather_severity(conn)
        if not rows:
            print("  (no data)")
            conn.close()
            return
        # total accidents per weather (decode coded values for readability)
        totals = {}
        sev_counts = {"1": 0, "2": 0, "3": 0}
        for weather, sev, cnt in rows:
            wname = config.WEATHER_MAP.get(str(weather).strip(), weather)
            totals[wname] = totals.get(wname, 0) + cnt
            sev_counts[sev] = sev_counts.get(sev, 0) + cnt
        total = sum(totals.values())
        print("Total accidents analysed: %d" % total)
        print("Accidents by weather:")
        analysis.bar_chart(list(totals.keys()), list(totals.values()))
        top_val = max(totals.values())
        top_names = [k for k, v in totals.items() if v == top_val]
        print("Most accidents happened in: %s (%d)" % (", ".join(top_names), top_val))
        sev_names = config.SEVERITY_MAP
        print("Severity: " + ", ".join("%s=%d" % (sev_names.get(k, k), v)
              for k, v in sev_counts.items()))
        # detailed table with decoded values
        decoded = [(config.WEATHER_MAP.get(str(w).strip(), w),
                    config.SEVERITY_MAP.get(str(s).strip(), s), n) for w, s, n in rows]
        print("\nDetailed table:")
        analysis.print_table(["Weather", "Severity", "Count"], decoded)
        logging.info("Ran Q1.")

    elif n == 2:
        print("\n--- Q2: Casualties by road type ---")
        cols, rows = database.q2_road_type_casualties(conn)
        decoded = [(config.ROAD_TYPE_MAP.get(str(r[0]).strip(), r[0]), r[1], r[2])
                    for r in rows]
        analysis.print_table(["Road type", "Accidents", "Casualties"], decoded)
        if rows:
            top = max(rows, key=lambda r: r[2])
            top_name = config.ROAD_TYPE_MAP.get(str(top[0]).strip(), top[0])
            print("Road type with most casualties: %s (%d casualties in %d accidents)."
                  % (top_name, top[2], top[1]))
        logging.info("Ran Q2.")

    elif n == 3:
        print("\n--- Q3: Accidents and casualties by speed limit ---")
        cols, rows = database.q3_speed_vs_casualties(conn)
        analysis.print_table(["Speed limit", "Avg casualties", "Accidents"], rows)
        if rows:
            xs = [float(r[0]) for r in rows]
            ys = [float(r[1]) for r in rows]
            a, b = analysis.linear_regression(xs, ys)
            print("  Linear regression: avg casualties = %.3f + %.3f * speed_limit"
                  % (a, b))
            print("Number of accidents by speed limit:")
            analysis.bar_chart([str(r[0]) + " mph" for r in rows],
                              [int(r[2]) for r in rows])
            top_n = max(rows, key=lambda r: int(r[2]))
            top_avg = max(rows, key=lambda r: float(r[1]))
            print("Most accidents (%d) happened at %s mph." % (int(top_n[2]), top_n[0]))
            print("Highest average casualties at %s mph (%.2f per accident)."
                  % (top_avg[0], float(top_avg[1])))
        logging.info("Ran Q3.")

    elif n == 4:
        print("\n--- Q4: Accidents by day of week ---")
        cols, rows = database.q4_peak_times(conn)
        # show day names instead of numbers
        named_rows = [(analysis.day_name(r[0]), r[1]) for r in rows]
        analysis.print_table(["Day", "Accidents"], named_rows)
        print("Accidents by day:")
        analysis.bar_chart([analysis.day_name(r[0]) for r in rows],
                          [r[1] for r in rows])
        if rows:
            top = max(rows, key=lambda r: r[1])
            print("Busiest day: %s (%d accidents)." % (analysis.day_name(top[0]), top[1]))
        logging.info("Ran Q4.")

    conn.close()


def show_dictionary(header):
    """Print the data dictionary (field names)."""
    if header is None:
        print("No data loaded yet.")
        return
    print("\nData dictionary (fields in the file):")
    for i, h in enumerate(header, 1):
        print("  %d. %s" % (i, h))


def startup_load():
    """Load and clean data automatically when the tool starts."""
    header = None
    # try the real data set first
    if os.path.exists(config.DATASET_PATH):
        print("Found real data set: %s" % config.DATASET_PATH)
        header, rows, removed = load_and_clean(config.DATASET_PATH)
    else:
        print("Real data set not found (%s)." % config.DATASET_PATH)
        print("Using sample file for demonstration: %s" % config.SAMPLE_PATH)
        header, rows, removed = load_and_clean(config.SAMPLE_PATH)

    if header is None:
        print("Could not load any data. Please check the file paths in config.py.")
        logging.error("No data could be loaded at startup.")
        return None

    print("\nData cleaned and ready to use (%d clean rows)." % len(rows))
    if config.DATASET_PATH not in ("",) and not os.path.exists(config.DATASET_PATH):
        print("Note: results below come from the sample file.")
        print("For a full analysis, place stats19_2024.csv in the data/ folder.")
    logging.info("Startup load complete: %d clean rows." % len(rows))
    return header


def main_menu(header):
    """Show the menu and handle the user's choice."""
    while True:
        print("\n=== Road Accident Analysis Tool ===")
        print("1. Q1: Accident severity by weather")
        print("2. Q2: Casualties by road type")
        print("3. Q3: Speed limit vs severity")
        print("4. Q4: Peak times and days")
        print("5. Show the data dictionary")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice in ("1", "2", "3", "4"):
            run_one_question(int(choice))
        elif choice == "5":
            show_dictionary(header)
        elif choice == "6":
            print("Goodbye.")
            logging.info("Tool closed by user.")
            break
        else:
            print("Invalid choice. Please type 1 to 6.")


def main():
    setup_logging()
    logging.info("Tool started.")
    print("Road Accident Analysis Tool")
    print("Loading and cleaning the data automatically...")
    header = startup_load()
    if header is None:
        return
    main_menu(header)


if __name__ == "__main__":
    main()
