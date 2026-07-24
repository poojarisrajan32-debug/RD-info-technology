import pandas as pd
import sqlite3

# Sample CSV
pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"],
    "score": [85, 90, 78]
}).to_csv("data.csv", index=False)

# Sample Excel
pd.DataFrame({
    "id": [1, 2, 3],
    "product": ["Widget", "Gadget", "Gizmo"],
    "price": [9.99, 19.99, 14.99]
}).to_excel("data.xlsx", index=False)

# Sample SQLite database
conn = sqlite3.connect("student.db")
conn.execute("DROP TABLE IF EXISTS students")
conn.execute("CREATE TABLE students (id INTEGER, name TEXT, grade TEXT)")
conn.executemany("INSERT INTO students VALUES (?,?,?)", [
    (1, "Dave", "A"), (2, "Eve", "B"), (3, "Frank", "A")
])
conn.commit()
conn.close()

print("Created data.csv, data.xlsx, and student.db in the current folder.")
