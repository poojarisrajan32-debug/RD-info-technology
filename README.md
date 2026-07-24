# Task 1: Data Collection and Cleaning

A Python project that demonstrates how to collect raw data from multiple sources — CSV, Excel, a REST API, and a SQL (SQLite) database — and clean it into an analysis-ready format.

## Features

- **Data Collection**
  - Load data from a CSV file (`pandas.read_csv`)
  - Load data from an Excel file (`pandas.read_excel`)
  - Fetch data from a public REST API (`requests`)
  - Query data from a SQLite database (`sqlite3` + `pandas.read_sql`)
- **Data Cleaning** (applied to every source collected)
  - Drop fully empty rows
  - Fill missing values (numeric columns → column mean, text columns → `"Unknown"`)
  - Remove duplicate rows
  - Normalize numeric columns to a 0–1 range (min-max normalization)
- Safe, crash-resistant file saving — handles locked files and permission errors gracefully
- Sample data generator so the project can be tested immediately, with no external files required

## Project Structure

```
.
├── create_sample_data.py               # Generates sample data.csv, data.xlsx, student.db
├── task1_data_collection_cleaning.py   # Main script: collects and cleans data
└── README.md
```

## Requirements

- Python 3.9+
- pandas
- requests
- openpyxl (required by pandas to read/write `.xlsx` files)

## Setup

1. Clone the repository:
   ```
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```

2. Install the required packages:
   ```
   pip install pandas requests openpyxl
   ```

## Usage

### 1. Generate sample data (optional, for testing)

If you don't already have `data.csv`, `data.xlsx`, and `student.db`, generate sample versions:

```
python create_sample_data.py
```

This creates all three files in the current folder.

### 2. Run the main script

```
python task1_data_collection_cleaning.py
```

The script will:
1. Load and print a preview of the CSV, Excel, API, and database data
2. Clean each dataset (fill missing values, remove duplicates, normalize numeric columns)
3. Save the cleaned datasets as CSV files inside a `Documents/task1_output` folder in your user directory

## Output

Cleaned files are saved to:

```
~/Documents/task1_output/
├── data_cleaned.csv
├── excel_data_cleaned.csv
├── api_data_cleaned.csv
└── database_data_cleaned.csv
```

Only files for sources that were successfully loaded will be created.

## Notes

- The API step uses `https://jsonplaceholder.typicode.com/posts` as a free sample API. If it returns an error (e.g. rate limiting or network restrictions), the script skips that step gracefully and continues with the rest.
- If a CSV/Excel file is open in another program (like Excel) while the script tries to save to it, the save is skipped with a warning instead of crashing.
- Missing `data.csv`, `data.xlsx`, or `student.db` are handled gracefully — the script reports which file is missing and continues with the remaining sources.

## License

MIT License (or replace with your preferred license)
