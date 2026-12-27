
import streamlit as st
import json
from pathlib import Path
from Apps.storage import initialize_database, save_confirmation

def show_checklist():

    # Ensure that the database exists
    initialize_database()

    # Obtain the root directory
    ROOT_DIR = Path(__file__).resolve().parent.parent

    # Locate the JSON file inside the data directory
    file_path = ROOT_DIR / "Data" / "data.json"

    # Read the JSON file
    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    # Extract the objectives from the dictionary
    objectives = data["objectives"]

    # Display the section title
    st.header("Study Preparation")

    # Ask for the user's name
    name = st.text_input("Enter your name")

    # Generate one checkbox for each objective
    checked = [st.checkbox(task) for task in objectives]

    # Check whether all objectives have been completed
    all_checked = bool(objectives) and all(checked)

    # Check whether the name is not empty
    valid_name = bool(name.strip())

    # Enable the button only when both conditions are satisfied
    if st.button("Confirm", disabled=not (all_checked and valid_name)):

        # Save the name and confirmation number in the database
        save_confirmation(name.strip())

        # Display a confirmation message
        st.success("Confirmation saved successfully!")
