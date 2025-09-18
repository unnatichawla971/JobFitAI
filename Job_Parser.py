"""
Job_Parser.py
-------------
Contains logic to parse raw job descriptions into structured JSON
using OpenAI GPT models.
"""
from openai import OpenAI
import json


def parse_job_description(extracted_text, api_key):
    """
        Parse a raw job description into a structured JSON object.
        Uses OpenAI GPT model with strict formatting rules.
        Returns a dict with standardized fields or an error if JSON parsing fails.
    """
    client = OpenAI(api_key=api_key)

    prompt = f"""
    You are a helpful assistant. Convert the following job description into a JSON object 
    with these exact keys:
    ["Gender", "City", "Country", "Monthly Rate", "Hourly Rate", "Platforms", 
    "Skills", "Software", "Job Types", "Content Verticals", "Creative Styles", "Job Description"]

    Rules:
    1. Numeric fields:
       - "Monthly Rate" and "Hourly Rate" should contain only digits (no currency symbols).
       - If the job description does not provide them, set value to -1.

    2. Simple string fields:
       - All text should be in lowercase.
       - If a value is missing, set it to "not provided".

    3. List-based fields:
       - Split comma-separated values into lists.
       - All items in the list should be lowercase and stripped of extra spaces.
       - If missing, set the list to [] (empty list).

    4. "Gender":
       - If missing or not specified, set value to "any".

    5. "Job Types":
       - This refers to the **specific roles or positions** the candidate will perform or is expected to have experience in.
       - Examples include: "video editor", "photographer", "content creator", "social media manager".
       - Extract all relevant roles mentioned in the job description and list them.
       - Normalize text (lowercase, strip spaces, remove extra words like "specialist" or "manager" if redundant).

    6. "Job Description":
       - Do NOT repeat the entire job description.
       - Instead, provide a concise 2–3 sentence summary of the role, in lowercase.

    7. Always return valid JSON only, no extra text, no explanations.

    Job Description:
    {extracted_text}
    """

    # Generate structured response using GPT
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that outputs only JSON."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    raw_output = response.choices[0].message.content.strip()

    # Ensure valid JSON output
    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        return {"error": raw_output}
