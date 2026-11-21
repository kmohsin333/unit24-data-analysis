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

    print("Loaded %d rows." % len(rows))
    logging.info("Loaded %d rows." % len(rows))

    rows, removed = cleaner.clean(rows)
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


def run_analysis():
    """Run all four analysis questions and print results."""
    if not os.path.exists(config.DB_PATH):
        print("No database found. Please load and clean data first (option 1).")
        return

    conn = sqlite3.connect(config.DB_PATH)
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)

    # Q1
    print("\n--- Q1: Accident severity by weather condition ---")
    cols, rows = database.q1_weather_severity(conn)
    analysis.print_table(cols, rows)
    logging.info("Ran Q1.")

    # Q2
    print("\n--- Q2: Casualties by road type ---")
    cols, rows = database.q2_road_type_casualties(conn)
    analysis.print_table(cols, rows)
    logging.info("Ran Q2.")

    # Q3
    print("\n--- Q3: Average casualties by speed limit ---")
    cols, rows = database.q3_speed_vs_casualties(conn)
    analysis.print_table(cols, rows)
    # simple linear regression in Python
    xs = [float(r[0]) for r in rows]
    ys = [float(r[1]) for r in rows]
    a, b = analysis.linear_regression(xs, ys)
    print("  Linear regression: casualties = %.3f + %.3f * speed_limit" % (a, b))
    logging.info("Ran Q3.")

    # Q4
    print("\n--- Q4: Accidents by day of week ---")
    cols, rows = database.q4_peak_times(conn)
    analysis.print_table(cols, rows)
    logging.info("Ran Q4.")

    conn.close()
    print("\nAnalysis complete. Results printed above.")


def show_dictionary(header):
    """Print the data dictionary (field names)."""
    if header is None:
        print("No data loaded yet.")
        return
    print("\nData dictionary (fields in the file):")
    for i, h in enumerate(header, 1):
        print("  %d. %s" % (i, h))


def main_menu():
    """Show the menu and handle the user's choice."""
    header = None
    while True:
        print("\n=== Road Accident Analysis Tool ===")
        print("1. Load and clean the data")
        print("2. Run the analysis (questions 1 to 4)")
        print("3. Show the data dictionary")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            path = input("File path (press Enter for %s): " % config.SAMPLE_PATH).strip()
            if path == "":
                path = config.SAMPLE_PATH
            header, rows, removed = load_and_clean(path)
        elif choice == "2":
            run_analysis()
        elif choice == "3":
            show_dictionary(header)
        elif choice == "4":
            print("Goodbye.")
            logging.info("Tool closed by user.")
            break
        else:
            print("Invalid choice. Please type 1, 2, 3 or 4.")


def main():
    setup_logging()
    logging.info("Tool started.")
    print("Road Accident Analysis Tool")
    print("Type 1, 2, 3 or 4 to choose an option.")
    main_menu()


if __name__ == "__main__":
    main()
