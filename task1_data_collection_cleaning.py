# ============================================
# Task 1: Data Collection and Cleaning
# ============================================

import pandas as pd
import requests
import sqlite3
import os

# All output files are written here. Change this if you don't have
# write access to your current folder (e.g. a network drive like H:\).
OUTPUT_DIR = os.path.join(os.path.expanduser("~"), "Documents", "task1_output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def safe_to_csv(data, filename):
    """Save a dataframe to CSV, but never crash the script if the
    file is locked (e.g. open in Excel) or the folder isn't writable."""
    path = os.path.join(OUTPUT_DIR, filename)
    try:
        data.to_csv(path, index=False)
        print(f"Saved: {path}")
    except PermissionError:
        print(f"Could not save {filename} -- the file may be open "
              f"in another program (e.g. Excel), or {OUTPUT_DIR} "
              f"is not writable. Close the file and try again.")

# ---------------------------------------------
# 1. Load Data from CSV File
# ---------------------------------------------
try:
    df = pd.read_csv("data.csv")
    print("CSV Data (raw):")
    print(df.head())
except FileNotFoundError:
    print("data.csv file not found.")
    df = pd.DataFrame()

# ---------------------------------------------
# 2. Load Data from Excel File
# ---------------------------------------------
try:
    excel_df = pd.read_excel("data.xlsx")
    print("\nExcel Data (raw):")
    print(excel_df.head())
except FileNotFoundError:
    print("data.xlsx file not found.")
    excel_df = pd.DataFrame()

# ---------------------------------------------
# 3. Collect Data from API
# ---------------------------------------------
url = "https://jsonplaceholder.typicode.com/posts"
api_df = pd.DataFrame()

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        api_data = response.json()
        api_df = pd.DataFrame(api_data)
        print("\nAPI Data (raw):")
        print(api_df.head())
        safe_to_csv(api_df, "api_data.csv")
    else:
        print(f"Failed to fetch API data. Status code: {response.status_code}")

except Exception as e:
    print("Error:", e)

# ---------------------------------------------
# 4. Read Data from SQLite Database
# ---------------------------------------------
sql_df = pd.DataFrame()

try:
    conn = sqlite3.connect("student.db")
    query = "SELECT * FROM students"
    sql_df = pd.read_sql(query, conn)
    print("\nDatabase Data (raw):")
    print(sql_df.head())
    conn.close()
except Exception as e:
    print("Database Error:", e)

# ============================================
# 5. Data Cleaning
# ============================================
# For each dataset collected above, handle missing values,
# remove duplicates, and (where useful) normalize numeric columns.

def clean_dataframe(data, name):
    """Clean a dataframe: drop empty rows, fill missing values,
    remove duplicates, and normalize numeric columns to 0-1 range."""
    if data.empty:
        print(f"\n{name}: no data to clean (empty dataframe).")
        return data

    cleaned = data.copy()

    # Drop rows that are entirely empty
    cleaned = cleaned.dropna(how="all")

    # Fill remaining missing values:
    # numeric columns -> column mean, text columns -> "Unknown"
    for col in cleaned.columns:
        if pd.api.types.is_numeric_dtype(cleaned[col]):
            cleaned[col] = cleaned[col].fillna(cleaned[col].mean())
        else:
            cleaned[col] = cleaned[col].fillna("Unknown")

    # Remove duplicate rows
    before = len(cleaned)
    cleaned = cleaned.drop_duplicates()
    after = len(cleaned)

    # Normalize numeric columns to a 0-1 range (min-max normalization)
    numeric_cols = cleaned.select_dtypes(include="number").columns
    for col in numeric_cols:
        col_min = cleaned[col].min()
        col_max = cleaned[col].max()
        if col_max != col_min:
            cleaned[f"{col}_normalized"] = (cleaned[col] - col_min) / (col_max - col_min)

    print(f"\n{name}: removed {before - after} duplicate row(s), missing values filled.")
    print(f"{name} (cleaned):")
    print(cleaned.head())

    return cleaned


clean_df = clean_dataframe(df, "CSV Data")
clean_excel_df = clean_dataframe(excel_df, "Excel Data")
clean_api_df = clean_dataframe(api_df, "API Data")
clean_sql_df = clean_dataframe(sql_df, "Database Data")

# Save cleaned outputs
if not clean_df.empty:
    safe_to_csv(clean_df, "data_cleaned.csv")
if not clean_excel_df.empty:
    safe_to_csv(clean_excel_df, "excel_data_cleaned.csv")
if not clean_api_df.empty:
    safe_to_csv(clean_api_df, "api_data_cleaned.csv")
if not clean_sql_df.empty:
    safe_to_csv(clean_sql_df, "database_data_cleaned.csv")

print("\nData Collection and Cleaning Completed Successfully")
print(f"All output files are saved in: {OUTPUT_DIR}")
