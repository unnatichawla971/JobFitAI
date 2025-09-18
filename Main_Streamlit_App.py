"""
Main_Streamlit_App.py
---------------------
Streamlit interface for Job Fit AI:
- Uploads and parses job descriptions
- Preprocesses candidates
- Generates embeddings
- Computes candidate-job match scores
- Sends automated emails
- Downloads top candidates CSV
"""
import streamlit as st
from Text_Extraction import extract_text   # Custom module: extracts text from uploaded files
from openai import OpenAI                  # OpenAI client for embeddings & parsing
from Pre_Processing import *               # Candidate preprocessing utilities
from Job_Parser import parse_job_description  # Job description parsing logic
from Scoring_Logic import *                # Candidate scoring logic
from Embeddings import *                   # Embedding generation logic
import yagmail                             # For sending automated emails
from Themes import *                       # Predefined UI themes for Streamlit app

OpenAI_API_KEY = "YOUR_API_KEY"
client = OpenAI(api_key=OpenAI_API_KEY)

yag = yagmail.SMTP(
    "YOUR_EMAIL",
    "YOUR_APP_PASSWORD"
)

# Initialize session state for candidate embeddings (to avoid recomputation)
if "candidate_embedding_generated" not in st.session_state:
    st.session_state["candidate_embedding_generated"] = False
    st.session_state["candidate_embeddings"] = {}

# Sidebar UI for theme selection and FAQ
with st.sidebar:
    st.title("Sidebar")
    theme_option = st.selectbox("Select a theme", list(themes.keys()))
    st.markdown("## Help & FAQ")
    with st.expander("Frequently Asked Questions"):
        st.markdown("""
                       **Q1:** What file formats can I upload for job descriptions?  
                       *You can upload .txt, .pdf, or .docx files. The system automatically extracts text from all supported formats.*

                       **Q2:** Is my data secure?  
                       *Absolutely. Candidate data, job descriptions, and email credentials are securely handled and never exposed publicly.*

                       **Q3:** Can I download the results? 
                       *Yes, top candidates can be downloaded as a CSV file for easy review and record keeping.*

                       📘 **Full Documentation:**  
                       <a href=" https://melodious-moonbeam-c9eba2.netlify.app" target="_blank" style="text-decoration: underline;">
                       Click here to view</a>
                       """, unsafe_allow_html=True)

# Apply selected UI theme
selected_theme = themes[theme_option]
apply_theme(selected_theme)

# Main app title
st.title("Job Fit AI")

# Upload job description file
uploaded_file = st.file_uploader(
    "Upload Job Description (.txt, .pdf, .docx)",
    type=["txt", "pdf", "docx"]
)

if uploaded_file is not None:
    # Step 1: Extract raw text from uploaded JD
    extracted_text = extract_text(uploaded_file)
    st.subheader("Extracted Job Description Text:")
    st.text_area("Text Output", value=extracted_text, height=300)

    # Step 2: Parse JD into structured JSON using LLM
    parsed_json = parse_job_description(extracted_text, st.secrets["OPENAI_API_KEY"])
    st.json(parsed_json)

    # Step 3: Load and preprocess candidate dataset
    candidates_data = preprocess_candidates("yourcsvfile")
    Emails = [
        "email1@example.com",
        "email2@example.com",
        "email3@example.com",
        # ... more placeholders
    ]
    candidates_data['Emails'] = Emails
    st.write("Candidate Data")
    st.write(candidates_data)

    # Step 4: Generate job embeddings
    job_embeddings = generate_job_embeddings(parsed_json)

    all_candidate_embeddings = []

    # Step 5: Generate or reuse candidate embeddings
    if not st.session_state["candidate_embedding_generated"]:
        for _, row in candidates_data.iterrows():
            emb = generate_candidate_embeddings(row)
            all_candidate_embeddings.append(emb)
        st.session_state["candidate_embedding_generated"] = True
    else:
        # Load embeddings from session cache
        all_candidate_embeddings = [
            st.session_state["candidate_embeddings"][row["First Name"] + " " + row["Last Name"]]
            for _, row in candidates_data.iterrows()
        ]

    # Step 6: Compute final candidate-job match scores
    final_result = compute_scores(
        candidates_data, parsed_json, client,
        job_embeddings, all_candidate_embeddings
    )

    st.write("Top 10 Candidates :- ")
    st.write(final_result.head(10))


    # Separate shortlisted and non-shortlisted candidates
    top_candidates = final_result.head(10)
    other_candidates = final_result.iloc[10:]

    # Step 7: Email automation for candidates
    if st.button('Generate Emails'):
        email_msg_body_passed = f"""
        Dear Candidate,

        We are pleased to inform you that you have been shortlisted for the next round of the selection process. 
        Congratulations on making it this far! We will be in touch soon with the details of the upcoming steps.

        Thank you for your interest and effort.

        Best regards,
        HR Team, XYZ Company
        """

        email_msg_body_rejected = f"""
        Dear Candidate,

        Thank you very much for applying and taking the time to participate in our selection process. 
        After careful consideration, we regret to inform you that you will not be moving forward at this time. 
        We truly appreciate your interest in XYZ Company and encourage you to apply for future opportunities.

        Best regards,
        HR Team, XYZ Company
        """

        # Notify shortlisted candidates
        for _, row in top_candidates.iterrows():
            try:
                yag.send(
                    to=row["Emails"],
                    subject="Next Round Shortlist - XYZ Company",
                    contents=email_msg_body_passed.replace("Candidate", row["First Name"])
                )
            except Exception as e:
                st.error(f"Failed to send email to {row['First Name']}: {e}")

        # Notify rejected candidates
        for _, row in other_candidates.iterrows():
            try:
                yag.send(
                    to=row["Emails"],
                    subject="Application Update - XYZ Company",
                    contents=email_msg_body_rejected.replace("Candidate", row["First Name"])
                )
            except Exception as e:
                st.error(f"Failed to send email to {row['First Name']}: {e}")

        st.success("Emails sent successfully!")

    # Step 8: Allow recruiters to download shortlisted candidates
    st.download_button(
        label="Download Top 10 Candidates",
        data=top_candidates.to_csv(index=False),
        file_name="top_10_candidates.csv",
        mime="text/csv"
    )
