"""
Embeddings.py
-------------
Handles embeddings generation for job descriptions and candidate profiles
using OpenAI embeddings API. Computes cosine similarity between embeddings.
"""
import streamlit as st
from openai import OpenAI
import numpy as np
import ast
from numpy import dot
from numpy.linalg import norm

# Initialize OpenAI client
OpenAI_API_KEY = st.secrets["OPENAI_API_KEY"]
client = OpenAI(api_key=OpenAI_API_KEY)


def generate_job_embeddings(job_json):
    """
    Generate embeddings for key fields in the job description.
    Cached in session_state for efficiency.
    Returns: {field_name: embedding}
    """
    if "job_embeddings" not in st.session_state:
        st.session_state["job_embeddings"] = {}

    embeddings = st.session_state["job_embeddings"]
    fields_to_embed = ["Job Description", "Creative Styles", "Content Verticals", "Job Types", "Skills"]

    for field in fields_to_embed:
        if field not in embeddings:
            value = job_json.get(field, "")
            text = " ".join(value) if isinstance(value, list) else str(value)

            response = client.embeddings.create(
                model="text-embedding-3-large",
                input=text
            )
            embeddings[field] = response.data[0].embedding

    return embeddings


def generate_candidate_embeddings(candidate_row):
    """
    Generate embeddings for candidate fields.
    Cached in session_state per candidate (by full name).
    Returns: {field_name: embedding}
    """
    embeddings_cache = st.session_state["candidate_embeddings"]
    candidate_key = candidate_row["First Name"] + " " + candidate_row["Last Name"]

    if candidate_key in embeddings_cache:
        return embeddings_cache[candidate_key]

    embeddings = {}
    fields_to_embed = ["Profile Description", "Creative Styles", "Content Verticals", "Job Types", "Skills"]

    for field in fields_to_embed:
        value = candidate_row.get(field, "")

        # Convert stringified lists to real lists
        if isinstance(value, str) and value.startswith("[") and value.endswith("]"):
            value = ast.literal_eval(value)

        text = " ".join(value) if isinstance(value, list) else str(value)

        response = client.embeddings.create(
            model="text-embedding-3-large",
            input=text
        )
        embeddings[field] = response.data[0].embedding

    embeddings_cache[candidate_key] = embeddings
    return embeddings


def cosine_similarity(emb1, emb2):
    """
    Compute cosine similarity between two embeddings.
    Normalizes vectors to handle magnitude differences.
    Returns similarity score in [0, 1].
    """
    if emb1 is None or emb2 is None or len(emb1) == 0 or len(emb2) == 0:
        return 0.2  # fallback score for missing data

    emb1, emb2 = np.array(emb1), np.array(emb2)
    emb1, emb2 = emb1 / np.linalg.norm(emb1), emb2 / np.linalg.norm(emb2)

    sim = np.dot(emb1, emb2)
    return max(0.0, min(1.0, sim))  # ensure valid range
