"""
Scoring_Logic_Functions.py
--------------------------
Contains functions to compute candidate-job matching scores.
Handles gender, numeric fields, location, views, past creators, and list-based matches.
"""
import numpy as np

def score_gender(candidate_gender, job_gender):
    if job_gender == 'any':
        if candidate_gender == 'not provided':
            return 0.5   # JD open, but CV silent → uncertain
        else:
            return 1.0   # JD open, CV has gender → fine
    elif candidate_gender == 'not provided':
        return 0.5       # JD specifies, CV silent → uncertain
    elif candidate_gender == job_gender:
        return 1.0       # Exact match
    else:
        return 0.0       # Explicit mismatch




def score_numeric(candidate_val, job_val):
    """
    Scoring for numeric fields like monthly rate or hourly rate.
    Returns a score between 0 and 1.

    Rules:
    - Both missing => 0.2
    - One missing => 0.4
    - Both present:
        * If candidate <= job => 1.0
        * If candidate > job => score = job / candidate
        * If candidate_val is 0 => return 0.0 to avoid division by zero
    """

    # 🔹 Convert values to float if possible
    try:
        candidate_val = float(candidate_val)
    except (ValueError, TypeError):
        candidate_val = -1  # treat as missing

    try:
        job_val = float(job_val)
    except (ValueError, TypeError):
        job_val = -1  # treat as missing

    # Case 1: Both missing
    if candidate_val == -1 and job_val == -1:
        return 0.2

    # Case 2: One missing
    if candidate_val == -1 or job_val == -1:
        return 0.4

    # Case 3: Both present
    if candidate_val == 0:
        return 0.0  # avoid division by zero

    if candidate_val <= job_val:
        return 1.0
    else:
        return job_val / candidate_val






def score_views(candidate_views, max_views):
    """
    Popularity scoring based on number of views.
    Uses log scaling to avoid huge impact from outliers.
    """
    if max_views > 0:
        return np.log1p(candidate_views) / np.log1p(max_views)
    return 0.0


def score_location(candidate_value, job_value):
    """
    Scoring for location fields like city or country.
    - Exact match: 1.0
    - Both missing: 0.2
    - One missing: 0.4
    - Different values: 0.0
    """
    if candidate_value == 'not provided' and job_value == 'not provided':
        return 0.2
    elif candidate_value == 'not provided' or job_value == 'not provided':
        return 0.4
    elif candidate_value == job_value:
        return 1.0
    else:
        return 0.0


def score_past_creators(candidate_list):
    """
    Tiny bonus if candidate has worked with any past creators.
    Returns 1.0 if list is non-empty, else 0.0
    """
    return 1.0 if candidate_list else 0.0


def exact_list_match_score(candidate_list, job_list):
    """
    Compute score based on matches between candidate's list and job's list.
    - Both not specified: 0.2
    - Job specified, candidate not specified: 0.0
    - Job not specified, candidate specified: 0.5
    - Both specified: (# of matches / # of job requirements)
    """
    if not job_list and not candidate_list:  # both missing
        return 0.2
    elif job_list and not candidate_list:  # job requires, candidate has none
        return 0.0
    elif not job_list and candidate_list:  # job open, candidate shows something
        return 0.5
    else:  # both specified
        matches = sum(1 for item in candidate_list if item in job_list)
        return matches / len(job_list) if job_list else 0.0


