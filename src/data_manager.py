import pandas as pd

# Σταθερές διαδρομές για τα 4 αρχεία CSV.
# Προϋπόθεση: το πρόγραμμα να τρέχει από τη ρίζα του repo.
JOBS_FILE = "data/jobs.csv"
JOB_SKILLS_FILE = "data/job_skills.csv"
CANDIDATES_FILE = "data/candidates.csv"
CANDIDATE_SKILLS_FILE = "data/candidate_skills.csv"


# -----------------------------
# Βοηθητικές συναρτήσεις
# -----------------------------

def load_csv(file_path):
    """Φορτώνει ένα CSV και επιστρέφει DataFrame."""
    return pd.read_csv(file_path, encoding="utf-8-sig")


def save_csv(df, file_path):
    """Αποθηκεύει ένα DataFrame σε CSV χωρίς index."""
    df.to_csv(file_path, index=False, encoding="utf-8-sig")


def normalize_yes_no(value):
    """
    Μετατρέπει διάφορες μορφές τιμών σε ΝΑΙ / ΟΧΙ.
    Αν η τιμή δεν είναι αποδεκτή, επιστρέφει None.
    """
    value = str(value).strip().upper()

    if value in ["ΝΑΙ", "NAI", "YES", "Y", "TRUE", "1"]:
        return "ΝΑΙ"
    if value in ["ΟΧΙ", "OXI", "NO", "N", "FALSE", "0"]:
        return "ΟΧΙ"

    return None


def valid_score(score):
    """
    Ελέγχει αν μια βαθμολογία είναι ακέραιος ή δεκαδικός
    μέσα στο εύρος 1-10.
    """
    try:
        score = float(score)
        return 1 <= score <= 10
    except:
        return False


# -----------------------------
# Συναρτήσεις φόρτωσης δεδομένων
# -----------------------------

def load_jobs():
    """Επιστρέφει το jobs.csv."""
    return load_csv(JOBS_FILE)


def load_job_skills():
    """Επιστρέφει το job_skills.csv."""
    return load_csv(JOB_SKILLS_FILE)


def load_candidates():
    """Επιστρέφει το candidates.csv."""
    return load_csv(CANDIDATES_FILE)


def load_candidate_skills():
    """Επιστρέφει το candidate_skills.csv."""
    return load_csv(CANDIDATE_SKILLS_FILE)


# -----------------------------
# Καταχώρηση θέσεων εργασίας
# -----------------------------

def add_job(job_id, title, overqualified):
    """
    Προσθέτει νέα θέση στο jobs.csv.

    Ελέγχει:
    - να μην υπάρχει ήδη το job_id
    - το overqualified να είναι ΝΑΙ / ΟΧΙ
    """
    jobs_df = load_jobs()

    job_id = str(job_id).strip()
    title = str(title).strip()
    overqualified = normalize_yes_no(overqualified)

    if overqualified is None:
        raise ValueError("Το overqualified πρέπει να είναι ΝΑΙ ή ΟΧΙ.")

    if job_id in jobs_df["job_id"].astype(str).str.strip().values:
        raise ValueError(f"Το job_id '{job_id}' υπάρχει ήδη.")

    new_row = pd.DataFrame([{
        "job_id": job_id,
        "title": title,
        "overqualified": overqualified
    }])

    jobs_df = pd.concat([jobs_df, new_row], ignore_index=True)
    save_csv(jobs_df, JOBS_FILE)


def add_job_skill(job_id, skill_name, required_score, mandatory):
    """
    Προσθέτει μια δεξιότητα σε συγκεκριμένη θέση εργασίας.

    Ελέγχει:
    - να υπάρχει το job_id στο jobs.csv
    - το required_score να είναι 1-10
    - το mandatory να είναι ΝΑΙ / ΟΧΙ
    - να μην υπάρχει ήδη το ίδιο skill για την ίδια θέση
    """
    jobs_df = load_jobs()
    job_skills_df = load_job_skills()

    job_id = str(job_id).strip()
    skill_name = str(skill_name).strip()
    mandatory = normalize_yes_no(mandatory)

    if job_id not in jobs_df["job_id"].astype(str).str.strip().values:
        raise ValueError(f"Το job_id '{job_id}' δεν υπάρχει στο jobs.csv.")

    if not valid_score(required_score):
        raise ValueError("Το required_score πρέπει να είναι από 1 έως 10.")

    if mandatory is None:
        raise ValueError("Το mandatory πρέπει να είναι ΝΑΙ ή ΟΧΙ.")

    duplicate = job_skills_df[
        (job_skills_df["job_id"].astype(str).str.strip() == job_id) &
        (job_skills_df["skill_name"].astype(str).str.strip() == skill_name)
    ]

    if not duplicate.empty:
        raise ValueError(f"Το skill '{skill_name}' υπάρχει ήδη για τη θέση '{job_id}'.")

    new_row = pd.DataFrame([{
        "job_id": job_id,
        "skill_name": skill_name,
        "required_score": float(required_score),
        "mandatory": mandatory
    }])

    job_skills_df = pd.concat([job_skills_df, new_row], ignore_index=True)
    save_csv(job_skills_df, JOB_SKILLS_FILE)


# -----------------------------
# Καταχώρηση υποψηφίων
# -----------------------------

def add_candidate(candidate_id, full_name, job_id, email="", phone=""):
    """
    Προσθέτει νέο υποψήφιο στο candidates.csv.

    Ελέγχει:
    - να μην υπάρχει ήδη το candidate_id
    - να υπάρχει το job_id στο jobs.csv
    """
    candidates_df = load_candidates()
    jobs_df = load_jobs()

    candidate_id = str(candidate_id).strip()
    full_name = str(full_name).strip()
    job_id = str(job_id).strip()
    email = str(email).strip()
    phone = str(phone).strip()

    if candidate_id in candidates_df["candidate_id"].astype(str).str.strip().values:
        raise ValueError(f"Το candidate_id '{candidate_id}' υπάρχει ήδη.")

    if job_id not in jobs_df["job_id"].astype(str).str.strip().values:
        raise ValueError(f"Το job_id '{job_id}' δεν υπάρχει στο jobs.csv.")

    new_row = pd.DataFrame([{
        "candidate_id": candidate_id,
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "job_id": job_id
    }])

    candidates_df = pd.concat([candidates_df, new_row], ignore_index=True)
    save_csv(candidates_df, CANDIDATES_FILE)


def add_candidate_skill(candidate_id, skill_name, candidate_score):
    """
    Προσθέτει βαθμολογία υποψηφίου σε μία δεξιότητα.

    Ελέγχει:
    - να υπάρχει το candidate_id
    - η βαθμολογία να είναι 1-10
    - να μην υπάρχει ήδη ίδια εγγραφή candidate_id + skill_name
    """
    candidates_df = load_candidates()
    candidate_skills_df = load_candidate_skills()

    candidate_id = str(candidate_id).strip()
    skill_name = str(skill_name).strip()

    if candidate_id not in candidates_df["candidate_id"].astype(str).str.strip().values:
        raise ValueError(f"Το candidate_id '{candidate_id}' δεν υπάρχει στο candidates.csv.")

    if not valid_score(candidate_score):
        raise ValueError("Το candidate_score πρέπει να είναι από 1 έως 10.")

    duplicate = candidate_skills_df[
        (candidate_skills_df["candidate_id"].astype(str).str.strip() == candidate_id) &
        (candidate_skills_df["skill_name"].astype(str).str.strip() == skill_name)
    ]

    if not duplicate.empty:
        raise ValueError(
            f"Υπάρχει ήδη βαθμολογία για τον υποψήφιο '{candidate_id}' "
            f"στη δεξιότητα '{skill_name}'."
        )

    new_row = pd.DataFrame([{
        "candidate_id": candidate_id,
        "skill_name": skill_name,
        "candidate_score": float(candidate_score)
    }])

    candidate_skills_df = pd.concat([candidate_skills_df, new_row], ignore_index=True)
    save_csv(candidate_skills_df, CANDIDATE_SKILLS_FILE)


# -----------------------------
# Συναρτήσεις χρήσης / προβολής
# -----------------------------

def get_job(job_id):
    """Επιστρέφει τα στοιχεία μιας θέσης."""
    jobs_df = load_jobs()
    result = jobs_df[jobs_df["job_id"].astype(str).str.strip() == str(job_id).strip()]
    return result


def get_job_skills(job_id):
    """Επιστρέφει τα skills μιας θέσης."""
    job_skills_df = load_job_skills()
    result = job_skills_df[
        job_skills_df["job_id"].astype(str).str.strip() == str(job_id).strip()
    ]
    return result


def get_candidate(candidate_id):
    """Επιστρέφει τα στοιχεία ενός υποψηφίου."""
    candidates_df = load_candidates()
    result = candidates_df[
        candidates_df["candidate_id"].astype(str).str.strip() == str(candidate_id).strip()
    ]
    return result


def get_candidate_skills(candidate_id):
    """Επιστρέφει τα skills και τις βαθμολογίες ενός υποψηφίου."""
    candidate_skills_df = load_candidate_skills()
    result = candidate_skills_df[
        candidate_skills_df["candidate_id"].astype(str).str.strip() == str(candidate_id).strip()
    ]
    return result


def get_candidates_for_job(job_id):
    """Επιστρέφει όλους τους υποψηφίους που ανήκουν σε μια θέση."""
    candidates_df = load_candidates()
    result = candidates_df[
        candidates_df["job_id"].astype(str).str.strip() == str(job_id).strip()
    ]
    return result
