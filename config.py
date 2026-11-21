# config.py
# All settings are kept here, at the top level, so they are easy to find and change.

DATASET_PATH = "data/stats19_2024.csv"   # the real data file (download from data.gov.uk)
SAMPLE_PATH = "data/sample_10_rows.csv" # small file used for demos and tests
DB_PATH = "data/accidents.db"            # SQLite database file
OUTPUT_DIR = "output"                   # folder for charts and result files
LOG_FILE = "tool.log"                   # log file name

# Fields that are numbers in the STATS19 data
NUMERIC_FIELDS = ["Speed_limit", "Number_of_Vehicles", "Number_of_Casualties",
                  "Accident_Severity", "Day_of_Week", "Urban_or_Rural_Area"]

# Fields that are text (categories) in the STATS19 data
TEXT_FIELDS = ["Road_Type", "Light_Conditions", "Weather_Conditions",
               "Road_Surface_Conditions"]

# Column used to detect exact duplicate rows
DUPLICATE_KEY = "Accident_Index"