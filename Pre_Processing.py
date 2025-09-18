"""
Pre_Processing.py
-----------------
This module handles preprocessing of candidate data from CSV files.
"""
import pandas as pd


def preprocess_candidates(csv_path):
    """
       Preprocess candidate data from a CSV file.
       - Fills missing values with defaults
       - Normalizes text fields (lowercase, stripped)
       - Converts comma-separated fields into lists
       Returns a cleaned pandas DataFrame.
    """
    candidates_data = pd.read_csv(csv_path, encoding="latin-1")


    # Numeric fields
    num_cols = ["Monthly Rate", "Hourly Rate", "# of Views by Creators"]
    candidates_data[num_cols] = candidates_data[num_cols].fillna(-1)

    # Simple string fields
    simple_cols = ["First Name", "Last Name", "Gender", "City", "Country", "Profile Description"]
    candidates_data[simple_cols] = candidates_data[simple_cols].fillna("not provided")
    for col in simple_cols:
        candidates_data[col] = candidates_data[col].str.lower().str.strip()

    # List fields
    list_cols = ["Platforms", "Skills", "Software", "Job Types", "Content Verticals", "Creative Styles", "Past Creators"]
    for col in list_cols:
        candidates_data[col] = candidates_data[col].fillna("")
        candidates_data[col] = candidates_data[col].apply(
            lambda x: [item.strip().lower() for item in x.split(",")] if x else []
        )
    return candidates_data
