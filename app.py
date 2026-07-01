import streamlit as st
import pandas as pd
from database import fetch, execute

st.title("Database Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Run Use Cases", "View Tables", "Run Queries"]
)

# ----------------------------
# RUN USE CASES
# ----------------------------
if menu == "Run Use Cases":
    st.header("Use Cases")

    name = st.text_input("Name")
    age = st.number_input("Age", 18, 100)

    if st.button("Add Student"):
        execute(
            "INSERT INTO Students (Name, Age) VALUES (?, ?)",
            (name, age)
        )
        st.success("Student added")


# ----------------------------
# VIEW TABLES (FIXED SAFELY)
# ----------------------------
elif menu == "View Tables":
    st.header("View Data")

    result = fetch("SELECT * FROM Students")

    # SAFETY CHECK (prevents unpack error)
    if isinstance(result, tuple) and len(result) == 2:
        cols, rows = result
        df = pd.DataFrame(rows, columns=cols)
    else:
        # fallback: treat as raw rows
        rows = result
        df = pd.DataFrame(rows)

    st.dataframe(df)


# ----------------------------
# RUN QUERIES (FIXED SAFELY)
# ----------------------------
elif menu == "Run Queries":
    st.header("Queries")

    query = st.selectbox("Choose Query", [
        "All Students",
        "Students over 20"
    ])

    if query == "All Students":
        result = fetch("SELECT * FROM Students")

    elif query == "Students over 20":
        result = fetch("SELECT * FROM Students WHERE Age > 20")

    # SAFE HANDLING
    if isinstance(result, tuple) and len(result) == 2:
        cols, rows = result
        df = pd.DataFrame(rows, columns=cols)
    else:
        rows = result
        df = pd.DataFrame(rows)

    st.dataframe(df)