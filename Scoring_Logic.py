"""
Scoring_Logic.py
----------------
Computes overall matching scores between candidates and a job description.
Weights multiple fields including gender, skills, software, job types, and embeddings.
"""
from Scoring_Logic_Functions import *
import pandas as pd
from Embeddings import *



def compute_scores(candidates_df, job_json, client,job_embeddings,all_candidate_embeddings):
    scores = []

    # Weight configuration for candidate-job matching.
    # Higher weight = more influence on final score.
    gender_weight = 0.01  # very low impact
    monthly_weight = 0.03  # small penalty if over budget
    hourly_weight = 0.03
    views_weight = 0.01  # minor factor
    city_weight = 0.03  # slight importance
    country_weight = 0.03
    past_creators_weight = 0.01  # very low impact

    profile_desc_weight = 0.12  # moderate importance
    job_types_weight = 0.15  # important
    skills_weight = 0.30  # primary driver
    software_weight = 0.12
    content_verticals_weight = 0.10
    creative_styles_weight = 0.05
    platforms_weight = 0.10

    max_views = candidates_df.get('# of Views by Creators', pd.Series([0])).max()

    for idx, row in candidates_df.iterrows():
        score = 0.0

        # Gender
        score += score_gender(
            row.get('Gender', 'not provided'),
            job_json.get('Gender', 'any')
        ) * gender_weight

        # Numeric fields
        score += score_numeric(
            row.get('Monthly Rate', -1),
            job_json.get('Monthly Rate', -1)
        ) * monthly_weight

        score += score_numeric(
            row.get('Hourly Rate', -1),
            job_json.get('Hourly Rate', -1)
        ) * hourly_weight

        # Views
        score += score_views(
            row.get('# of Views by Creators', 0),
            max_views
        ) * views_weight

        # Location fields
        score += score_location(
            row.get('City', 'not provided'),
            job_json.get('City', 'not provided')
        ) * city_weight

        score += score_location(
            row.get('Country', 'not provided'),
            job_json.get('Country', 'not provided')
        ) * country_weight

        # Past creators
        score += score_past_creators(
            row.get('Past Creators', [])
        ) * past_creators_weight

        # Exact list match fields
        score += exact_list_match_score(
            row.get('Platforms', []),
            job_json.get('Platforms', [])
        ) * platforms_weight

        score += exact_list_match_score(
            row.get('Software', []),
            job_json.get('Software', [])
        ) * software_weight


        candidate = all_candidate_embeddings[idx]
        # Profile description vs Job Description embeddings
        score += cosine_similarity(job_embeddings['Job Description'],candidate['Profile Description']) * profile_desc_weight

        # Embedding-based list fields
        score += cosine_similarity(job_embeddings['Skills'],candidate['Skills']) * skills_weight

        score += cosine_similarity(job_embeddings['Content Verticals'],candidate['Content Verticals']) * content_verticals_weight

        score += cosine_similarity(job_embeddings['Creative Styles'],candidate['Creative Styles']) * creative_styles_weight

        score += cosine_similarity(job_embeddings['Job Types'],candidate['Job Types']) * job_types_weight

        # Append raw score
        scores.append(score)



    candidates_df['score'] = scores
    return candidates_df.sort_values(by='score', ascending=False)
