# config.py
# All settings are kept here, at the top level, so they are easy to find and change.

DATASET_PATH = "data/stats19_2024.csv"   # the real data file (download from data.gov.uk)
SAMPLE_PATH = "data/sample_10_rows.csv" # small file used for demos and tests
DB_PATH = "data/accidents.db"            # SQLite database file
OUTPUT_DIR = "output"                   # folder for charts and result files
LOG_FILE = "tool.log"                   # log file name

# Fields that are numbers in the STATS19 data (real column names are snake_case)
NUMERIC_FIELDS = ["speed_limit", "number_of_vehicles", "number_of_casualties",
                  "collision_severity", "day_of_week", "urban_or_rural_area"]

# Fields that are text (categories) in the STATS19 data
TEXT_FIELDS = ["road_type", "light_conditions", "weather_conditions",
               "road_surface_conditions"]

# Column used to detect exact duplicate rows
DUPLICATE_KEY = "collision_index"

# Decoding maps for the coded STATS19 fields (makes output readable)
WEATHER_MAP = {
    "1": "Fine, no high winds", "2": "Raining, no high winds",
    "3": "Snowing, no high winds", "4": "Fine, high winds",
    "5": "Raining, high winds", "6": "Snowing, high winds",
    "7": "Fog or mist", "8": "Other", "9": "Unknown", "-1": "Missing",
}
ROAD_TYPE_MAP = {
    "1": "Roundabout", "2": "One way street", "3": "Dual carriageway",
    "6": "Single carriageway", "7": "Slip road", "9": "Unknown",
    "-1": "Missing",
}
SEVERITY_MAP = {"1": "Fatal", "2": "Serious", "3": "Slight"}