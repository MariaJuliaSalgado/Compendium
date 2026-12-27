
import streamlit as st
import sqlite3
import pandas as pd

from contextlib import closing
from Apps.storage import DB_PATH


def show_database():

    # Create a button that can be switched on and off
    show = st.toggle("Show database")

    # Display the database only when the toggle is activated
    if show:

        # Connect to the existing SQLite database
        with closing(sqlite3.connect(DB_PATH)) as conn:

            # Retrieve all records from the confirmations table
            # ORDER BY id DESC displays the newest records first
            df = pd.read_sql_query(
                "SELECT * FROM confirmations ORDER BY id DESC",
                conn
            )

        # Display the database as an interactive table
        # hide_index removes the additional Pandas index column
        st.dataframe(df, hide_index=True)

        # Display the total number of saved records
        st.write(f"Total records: {len(df)}")
