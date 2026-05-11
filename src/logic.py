# κώδικας για mandatory skills - αποκλεισμός υποψηφίων

import pandas as pd
from math import dist

JOBS_FILE = "data/jobs.csv"
JOB_SKILLS_FILE = "data/job_skills.csv"
CANDIDATES_FILE = "data/candidates.csv"
CANDIDATE_SKILLS_FILE = "data/candidate_skills.csv"


def load_data():
    jobs_df = pd.read_csv(JOBS_FILE, encoding="utf-8-sig")
    job_skills_df = pd.read_csv(JOB_SKILLS_FILE, encoding="utf-8-sig")
    candidates_df = pd.read_csv(CANDIDATES_FILE, encoding="utf-8-sig")
    candidate_skills_df = pd.read_csv(CANDIDATE_SKILLS_FILE, encoding="utf-8-sig")

    return jobs_df, job_skills_df, candidates_df, candidate_skills_df


def candidates_requirements(job_id, job_skills_df, candidates_df, candidate_skills_df):
    job_skills = job_skills_df[
        job_skills_df["job_id"].astype(str).str.strip() == str(job_id).strip()
    ]

    mandatory_skills = job_skills[
        job_skills["mandatory"].astype(str).str.strip().str.upper() == "ΝΑΙ"
    ]

    job_candidates = candidates_df[
        candidates_df["job_id"].astype(str).str.strip() == str(job_id).strip()
    ]

    passed_ids = []
    excluded_ids = []

    for _, candidate in job_candidates.iterrows():
        cid = str(candidate["candidate_id"]).strip()

        cand_scores = candidate_skills_df[
            candidate_skills_df["candidate_id"].astype(str).str.strip() == cid
        ]

        excluded = False

        for _, mskill in mandatory_skills.iterrows():
            skill_name = str(mskill["skill_name"]).strip()
            required_score = float(mskill["required_score"])

            match = cand_scores[
                cand_scores["skill_name"].astype(str).str.strip() == skill_name
            ]

            if match.empty:
                excluded = True
                break

            candidate_score = float(match.iloc[0]["candidate_score"])

            if candidate_score < required_score:
                excluded = True
                break

        if excluded:
            excluded_ids.append(cid)
        else:
            passed_ids.append(cid)

    return passed_ids, excluded_idsceholder
