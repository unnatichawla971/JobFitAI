Job Fit AI – Candidate-Job Matching System

Video Demo  :- 

📹 **Watch Demo Video:** [Job Fit AI Demo](https://www.loom.com/share/fe312e43989640f6890ed04fe237b698)

1. Project Overview

Job Fit AI is a smart web application built using Streamlit and OpenAI embeddings that automates candidate-job matching. It empowers recruiters to identify the most suitable candidates efficiently, reducing manual screening effort while improving hiring accuracy.

This tool is ideal for organizations looking to streamline recruitment, leverage AI-powered scoring, and maintain clear communication with applicants.

2. Key Features

Automated Job Parsing & OCR

Extracts text from uploaded job description files (.txt, .pdf, .docx)

Uses OCR for scanned documents when required

Converts job descriptions into structured JSON for analysis

Candidate Preprocessing

Cleans and organizes candidate data from CSV files

Prepares profiles for embedding-based matching

Embedding-Based Candidate Matching

Converts both job descriptions and candidate profiles into vector embeddings using OpenAI

Computes similarity scores across multiple dimensions

Comprehensive Scoring System

Scores candidates based on skills, software knowledge, creative styles, job types, profile description, location, and more

Configurable weighting to prioritize different factors

Customizable UI Themes

Multiple pre-defined UI themes for better user experience

Automated Candidate Communication

Sends personalized emails to shortlisted and rejected candidates

Downloadable Reports

Recruiters can download the top candidate lists as CSV files for record-keeping or further review

Full Documentation

Hosted online and fully documented for easy reference: Job Fit AI Docs

3. Features in Action

Upload a job description in .txt, .pdf, or .docx format

Review the extracted text and parsed JSON

Preprocess candidate data from CSV

Generate embeddings for both job and candidate profiles

Compute match scores and view top candidates

Send automated emails to candidates

Download the top 10 candidate list for record-keeping

4. Installation / Requirements

Prerequisites:

Python 3.10+

Git (optional, if cloning from GitHub)

OpenAI API key for embedding generation

Email account with app password for sending notifications (e.g., Gmail)

5. Usage

Run the app:

streamlit run Main_Streamlit_App.py


Upload a job description file

Review the parsed job description and extracted text

The system will compute candidate-job match scores automatically

View the top 10 candidates in the dashboard

Send emails to shortlisted and rejected candidates using the “Generate Emails” button

Download the top candidates as CSV via the download button

6. Notes

Keep secrets.toml private — it contains sensitive API keys and email credentials. Never upload it to GitHub.

If not using secrets.toml, replace placeholders like YOUR_API_KEY, YOUR_EMAIL, and YOUR_APP_PASSWORD in the main script before running the app.

Ensure candidates.csv is in the project folder and correctly formatted.

Active internet connection is required for OpenAI API calls and email functionality.

Tested on Python 3.10+ and Streamlit 1.25+; older versions may cause compatibility issues.
