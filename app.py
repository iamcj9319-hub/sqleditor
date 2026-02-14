import streamlit as st
import sqlite3
import pandas as pd
import os

st.set_page_config(page_title="SQLite Editor", layout="wide")

st.title("🔎 SQLite SQL Editor (Read-Only Mode)")

# ===== DATABASE PATH INPUT =====
db_path = st.text_input(
    "Enter SQLite Database Path:",
    value="C:/Users/CJ/Documents/hostinger/sqleditor/test.db"
)

# ===== CONNECT BUTTON =====
if st.button("Connect to Database"):

    if not os.path.exists(db_path):
        st.error("Database file not found!")
    else:
        st.success("Database file found.")

        try:
            conn = sqlite3.connect(db_path)
            st.session_state.conn = conn
            st.success("Connected successfully.")
        except Exception as e:
            st.error(f"Connection failed: {e}")

# ===== QUERY AREA =====
if "conn" in st.session_state:

    st.subheader("SQL Query (SELECT Only)")

    query = st.text_area(
        "Write your SQL query:",
        height=200,
        value="SELECT name FROM sqlite_master WHERE type='table';"
    )

    if st.button("Execute Query"):

        # Basic protection: only allow SELECT
        forbidden_keywords = ["INSERT", "UPDATE", "DELETE", "DROP", "ALTER"]

        if any(word in query.upper() for word in forbidden_keywords):
            st.error("❌ Only SELECT queries are allowed in Phase 1.")
        else:
            try:
                conn = sqlite3.connect(db_path, check_same_thread=False)
                df = pd.read_sql_query(query, conn)
                conn.close()

                # Limit rows for safety
                max_rows = 500
                if len(df) > max_rows:
                    st.warning(f"Result limited to first {max_rows} rows.")
                    df = df.head(max_rows)

                st.dataframe(df, use_container_width=True)

            except Exception as e:
                st.error(f"Query error: {e}")
