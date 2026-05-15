import pandas as pd

# =========================
# Σταθερές αρχείων CSV
# =========================

JOBS_FILE = "data/jobs.csv"
JOB_SKILLS_FILE = "data/job_skills.csv"
CANDIDATES_FILE = "data/candidates.csv"
CANDIDATE_SKILLS_FILE = "data/candidate_skills.csv"


# =========================
# Βοηθητικές συναρτήσεις
# =========================

def load_csv(file_path):
    """Φορτώνει ένα CSV και επιστρέφει DataFrame."""
    return pd.read_csv(file_path, encoding="utf-8-sig")


def save_csv(df, file_path):
    """Αποθηκεύει ένα DataFrame σε CSV. Το False ξαφάνιση αρίθμηση στα αριστερά."""
    df.to_csv(file_path, index=False, encoding="utf-8-sig")


def normalize_yes_no(value):
    """
    Δέχεται διάφορες μορφές και επιστρέφει ΝΑΙ ή ΟΧΙ.
    Αν η τιμή δεν είναι σωστή, επιστρέφει None.
    """
    value = str(value).strip().upper()
    if value != 'ΝΑΙ' and value != 'ΟΧΙ':
        print('Εισάγετε ΝΑΙ/ΟΧΙ')
		returnn None
    if value == 'ΝΑΙ':
        return 'ΝΑΙ'
   if value =='ΟΧΙ':
        return 'ΟΧΙ'

   #if value in ["ΝΑΙ", "NAI", "YES", "Y", "TRUE", "1"]:
        #return "ΝΑΙ" 
    #if value in ["ΟΧΙ", "OXI", "NO", "N", "FALSE", "0"]:
        #return "ΟΧΙ"
    #return None

def valid_score(score):
    """Ελέγχει αν η βαθμολογία είναι αριθμός από 1 έως 10."""
    try:
        score = float(score)
        return 1 <= score <= 10
    except:
        return False


#def check_columns(df, required_columns, file_name):
#    """Ελέγχει ότι υπάρχουν οι βασικές στήλες στο DataFrame."""
#    missing = [col for col in required_columns if col not in df.columns]

#    if missing:
       raise ValueError(f"Στο {file_name} λείπουν οι στήλες: {missing}")


# =========================
# Φόρτωση δεδομένων
# =========================

def load_jobs():
    """Φορτώνει το jobs.csv."""
    df = load_csv(JOBS_FILE)
    #check_columns(df, ["job_id", "title", "overqualified"], "jobs.csv")
    return df

def load_job_skills():
    """Φορτώνει το job_skills.csv."""
    df = load_csv(JOB_SKILLS_FILE)
    #check_columns(df, ["job_id", "skill_name", "required_score", "mandatory"], "job_skills.csv")
    return df

def load_candidates():
    """Φορτώνει το candidates.csv."""
    df = load_csv(CANDIDATES_FILE)
    #check_columns(df, ["candidate_id", "full_name", "job_id"], "candidates.csv")
    return df

def load_candidate_skills():
    """Φορτώνει το candidate_skills.csv."""
    df = load_csv(CANDIDATE_SKILLS_FILE)
    #check_columns(df, ["candidate_id", "skill_name", "candidate_score"], "candidate_skills.csv")
    return df

# =========================
# Καταχώρηση θέσεων
# =========================

def add_job(job_id, title, overqualified):
    """
    Προσθέτει νέα θέση εργασίας στο jobs.csv.
    """
    jobs_df = load_jobs()

    job_id = str(job_id).strip()
    title = str(title).strip()
    overqualified = normalize_yes_no(overqualified)

    if job_id == "":
        raise ValueError("Το job_id δεν μπορεί να είναι κενό.")

    if title == "":
        raise ValueError("Ο τίτλος θέσης δεν μπορεί να είναι κενός.")

    if overqualified is None:
        raise ValueError("Το overqualified πρέπει να είναι ΝΑΙ ή ΟΧΙ.")

    existing_ids = jobs_df["job_id"].str.strip()

    if job_id in existing_ids.values:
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
    Προσθέτει μία δεξιότητα σε συγκεκριμένη θέση εργασίας.
    """
    jobs_df = load_jobs()
    job_skills_df = load_job_skills()

    job_id = str(job_id).strip()
    skill_name = str(skill_name).strip()
    mandatory = normalize_yes_no(mandatory)

    valid_job_ids = jobs_df["job_id"].str.strip()

    if job_id not in valid_job_ids.values:
        raise ValueError(f"Το job_id '{job_id}' δεν υπάρχει στο jobs.csv.")

    if skill_name == "":
        raise ValueError("Το skill_name δεν μπορεί να είναι κενό.")

    if not valid_score(required_score):
        raise ValueError("Το required_score πρέπει να είναι από 1 έως 10.")

    if mandatory is None:
        raise ValueError("Το mandatory πρέπει να είναι ΝΑΙ ή ΟΧΙ.")

	#  Έλεγχος για διπλότυπες καταχωρήσεις job skills. Απαιτείται;
    # duplicate = job_skills_df[
    #    (job_skills_df["job_id"].str.strip() == job_id) &
    #    (job_skills_df["skill_name"].str.strip() == skill_name)
    #]

    #if not duplicate.empty:
    #    raise ValueError(f"Το skill '{skill_name}' υπάρχει ήδη για τη θέση '{job_id}'.")

    new_row = pd.DataFrame([{
        "job_id": job_id,
        "skill_name": skill_name,
        "required_score": float(required_score),
        "mandatory": mandatory
    }])

    job_skills_df = pd.concat([job_skills_df, new_row], ignore_index=True)
    save_csv(job_skills_df, JOB_SKILLS_FILE)


# =========================
# Καταχώρηση υποψηφίων
# =========================

def add_candidate(candidate_id, full_name, job_id, email="", phone=""):
    """
    Προσθέτει νέο υποψήφιο στο candidates.csv.
    """
    candidates_df = load_candidates()
    jobs_df = load_jobs()

    candidate_id = str(candidate_id).strip()
    full_name = str(full_name).strip()
    job_id = str(job_id).strip()
    email = str(email).strip()
    phone = str(phone).strip()

    if candidate_id == "":
        raise ValueError("Το candidate_id δεν μπορεί να είναι κενό.")

    if full_name == "":
        raise ValueError("Το full_name δεν μπορεί να είναι κενό.")

    valid_job_ids = jobs_df["job_id"].str.strip()

    if job_id not in valid_job_ids.values:
        raise ValueError(f"Το job_id '{job_id}' δεν υπάρχει στο jobs.csv.")

    existing_ids = candidates_df["candidate_id"].str.strip()

    if candidate_id in existing_ids.values:
        raise ValueError(f"Το candidate_id '{candidate_id}' υπάρχει ήδη.")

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
    """
    candidates_df = load_candidates()
    candidate_skills_df = load_candidate_skills()

    candidate_id = str(candidate_id).strip()
    skill_name = str(skill_name).strip()

    if candidate_id == "":
        raise ValueError("Το candidate_id δεν μπορεί να είναι κενό.")

    if skill_name == "":
        raise ValueError("Το skill_name δεν μπορεί να είναι κενό.")

    valid_candidate_ids = candidates_df["candidate_id"].str.strip()

    if candidate_id not in valid_candidate_ids.values:
        raise ValueError(f"Το candidate_id '{candidate_id}' δεν υπάρχει στο candidates.csv.")

    if not valid_score(candidate_score):
        raise ValueError("Το candidate_score πρέπει να είναι από 1 έως 10.")

    #duplicate = candidate_skills_df[
    #    (candidate_skills_df["candidate_id"].str.strip() == candidate_id) &
    #    (candidate_skills_df["skill_name"].str.strip() == skill_name)
    #]

    #if not duplicate.empty:
    #    raise ValueError(
    #        f"Υπάρχει ήδη βαθμολογία για τον υποψήφιο '{candidate_id}' "
    #        f"στη δεξιότητα '{skill_name}'."
    #    )

    new_row = pd.DataFrame([{
        "candidate_id": candidate_id,
        "skill_name": skill_name,
        "candidate_score": float(candidate_score)
    }])

    candidate_skills_df = pd.concat([candidate_skills_df, new_row], ignore_index=True)
    save_csv(candidate_skills_df, CANDIDATE_SKILLS_FILE)


# =========================
# Ανάγνωση / χρήση δεδομένων (για να πάρουν τα άλλα μέλη έτοιμα δεδομένα. 
# =========================

def get_all_jobs():
    """Επιστρέφει όλες τις θέσεις εργασίας."""
    return load_jobs()

def get_job_skills_by_job(job_id):
    """Επιστρέφει τα skills μιας συγκεκριμένης θέσης."""
    job_skills_df = load_job_skills()
    job_id = str(job_id).strip()

    return job_skills_df[
        job_skills_df["job_id"].str.strip() == job_id
    ]

def get_all_candidates():
    """Επιστρέφει όλους τους υποψηφίους."""
    return load_candidates()

def get_candidates_by_job(job_id):
    """Επιστρέφει τους υποψηφίους μιας συγκεκριμένης θέσης."""
    candidates_df = load_candidates()
    job_id = str(job_id).strip()

    return candidates_df[
        candidates_df["job_id"].str.strip() == job_id
    ]

def get_candidate_skills_by_candidate(candidate_id):
    """Επιστρέφει τα skills ενός συγκεκριμένου υποψηφίου."""
    candidate_skills_df = load_candidate_skills()
    candidate_id = str(candidate_id).strip()

    return candidate_skills_df[
        candidate_skills_df["candidate_id"].str.strip() == candidate_id
    ]
