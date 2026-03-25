import streamlit as st  # web interface library
import sqlite3          # database connection
import pandas as pd     # displays data as a table

# ── page setup ──────────────────────────────────────────
st.set_page_config(page_title="DB Manager", page_icon="🗄️")
st.title("🗄️ Database Manager")

# ── connect to database ──────────────────────────────────
def get_connection():
    return sqlite3.connect("company.db")  # opens the database file

# ── sidebar: show table names ────────────────────────────
st.sidebar.header("Tables")
conn = get_connection()
tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()  # gets all table names from the database
for table in tables:
    st.sidebar.write(f"📋 {table[0]}")  # display each table name
conn.close()

# ── main area: query input ───────────────────────────────
st.subheader("Run a Query")
query = st.text_area(
    "Enter SQL query:",
    value="SELECT * FROM employees",  # default example query
    height=100
)

if st.button("Run Query"):  # when user clicks the button
    try:
        conn = get_connection()
        df = pd.read_sql_query(query, conn)  # run query, load into table
        conn.close()
        st.success(f"Found {len(df)} rows")  # show row count
        st.dataframe(df)                      # display results as table
    except Exception as e:
        st.error(f"Error: {e}")  # show error message if query fails