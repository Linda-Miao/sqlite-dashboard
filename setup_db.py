# setup_db.py
# it use python to create a SQLite database file named "company.db" with two tables: "employees" and "departments". It also inserts some test data into these tables. The script is idempotent, meaning you can run it multiple times without causing errors or duplicate entries due to the use of "IF NOT EXISTS" and "OR IGNORE" in the SQL statements.
# python = manager; sql = instructions; sqlite3 = the filling cabinet;
import sqlite3 # import Python's built-in SQLite module, no extra installation needed

conn = sqlite3.connect("company.db") # connect to database, creates the file if it doesn't exist
cursor = conn.cursor() # create a cursor object to execute SQL commands

# executescript() runs multiple SQL statements at once
cursor.executescript("""
-- create employees table (IF NOT EXISTS = skip if table already exists, no error)
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY, -- employee ID, primary key (unique, no duplicates allowed)
    name TEXT NOT NULL, -- employee name, TEXT = string type, NOT NULL = cannot be empty
    department TEXT, -- department name
    salary REAL, -- salary, REAL = decimal number type
    hire_date TEXT -- hire date, stored as text in '2022-03-15' format
);

CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY, -- department ID, primary key
    name TEXT NOT NULL, -- department name
    budget REAL -- department budget
);

-- insert employee test data (OR IGNORE = skip if id already exists, no duplicate inserts)
INSERT OR IGNORE INTO employees VALUES
(1, 'Alice Chen', 'Engineering', 95000, '2022-03-15'),
(2, 'Bob Smith', 'HR', 65000, '2021-07-01'),
(3, 'Carol Wu', 'Engineering', 105000, '2020-01-10'),
(4, 'David Lee', 'Finance', 80000, '2023-05-20'),
(5, 'Emma Davis', 'HR', 70000, '2022-11-30');
-- insert department test data
INSERT OR IGNORE INTO departments VALUES
(1, 'Engineering', 500000),
(2, 'HR', 200000),
(3, 'Finance', 300000);
""")

conn.commit() # saves changes to the database
conn.close() # close the connection to free up resources, important to do after finishing database operations
print("Database setup complete.")
