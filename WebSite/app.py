
import streamlit as st
import json
from pathlib import Path

# Import the checklist functionality
from Apps.checklist import show_checklist
from Apps.history import show_database

# Configure the website
st.set_page_config(page_title="Study Planner")

# Display the main title
st.title("Study Planner")

# Display the checklist section
show_checklist()

# Create a visual separator
st.divider()

# Display the database visualization component
show_database()
