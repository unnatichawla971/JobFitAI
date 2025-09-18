import streamlit as st
from Scoring_Logic import compute_scores
from openai import OpenAI
import pandas as pd
from Embeddings import *

if "candidate_embedding_generated" not in st.session_state:
    st.session_state["candidate_embedding_generated"] = False
    st.session_state["candidate_embeddings"] = {}

# OpenAI client
OpenAI_API_KEY = st.secrets["OPENAI_API_KEY"]
client = OpenAI(api_key=OpenAI_API_KEY)

# Job description
job_json = {
    "Profile Description": "Looking for a versatile creative professional experienced in content creation, video editing, and social media management. Must have strong skills in project management, audience engagement, and software like Adobe Suite and Figma. Passion for storytelling and working with diverse content verticals such as Travel, Tech, Lifestyle, and Entertainment. Should be adaptable, proactive, and collaborative.",
    "Gender": "Any",
    "City": "United States",
    "Country": "United States",
    "Job Types": "Video Editor, Social Media Manager, Content Creator, Ideation Strategist",
    "Skills": "Audience Retention, Storyboarding, Video Editing, Project Management, Social Media Scheduling, Research, Copywriting",
    "Software": "Adobe Premiere Pro, Adobe After Effects, Figma, Slack, Trello, Notion",
    "Content Verticals": "Travel, Tech & Startup, Food & Cooking, Lifestyle & Vlogs, Entertainment, Self-Help, Gaming",
    "Creative Styles": "Energetic, Laid Back, High Production, Peaceful, Aesthetic",
    "Platforms": "YouTube, TikTok, Instagram, Facebook, Snapchat, Spotify",
    "Monthly Rate": 7000,
    "Hourly Rate": 60,
}





# Read candidates CSV
candidates_df = pd.read_csv('candidates.csv')

# Display candidates
st.write("Candidate Data")
st.write(candidates_df)

job_embeddings = generate_job_embeddings(job_json)

all_candidate_embeddings = []

if not st.session_state["candidate_embedding_generated"]:
  # Generate embeddings for each candidate
  for _, row in candidates_df.iterrows():
    emb = generate_candidate_embeddings(row)
    all_candidate_embeddings.append(emb)

  st.session_state["candidate_embedding_generated"] = True
else:
  # Load cached embeddings from session
  all_candidate_embeddings = [st.session_state["candidate_embeddings"][row["Name"]]
                              for _, row in candidates_df.iterrows()]


# Compute scores
final_result = compute_scores(candidates_df, job_json, client,job_embeddings,all_candidate_embeddings)

# Display final scored results
st.write("Final Scores")
st.write(final_result)
