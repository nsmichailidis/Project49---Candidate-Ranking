import pandas as pd

# Τα 4 βασικά αρχεία που θα χρησιμοποιήσουμε στο project
JOBS_FILE = "data/jobs.csv"
JOB_SKILLS_FILE = "data/job_skills.csv"
CANDIDATES_FILE = "data/candidates.csv"
CANDIDATE_SKILLS_FILE = "data/candidate_skills.csv"

def load_csv(file_path):
    """Διαβάζει ένα csv και το γυρνάει σε DataFrame."""
    return pd.read_csv(file_path, encoding="utf-8-sig")

def check_columns(df, needed_cols, file_name, errors):
    """Βλέπει αν λείπουν βασικές στήλες."""
    missing = [col for col in needed_cols if col not in df.columns]
    if missing:
        errors.append(f"{file_name}: λείπουν οι στήλες {missing}")

def check_empty(df, columns, file_name, errors):
    """Βλέπει αν υπάρχουν κενά σε βασικά πεδία."""
    for col in columns:
        empty = df[col].isna() | (df[col].astype(str).str.strip() == "")
        if empty.any():
            errors.append(f"{file_name}: η στήλη '{col}' έχει κενές τιμές")


def check_score_range(df, column, file_name, errors):
    """Οι βαθμολογίες είναι από 1 μέχρι 10;"""
    values = pd.to_numeric(df[column], errors="coerce")
    wrong = values.isna() | (values < 1) | (values > 10)
    if wrong.any():
        errors.append(f"{file_name}: η στήλη '{column}' πρέπει να έχει μόνο τιμές 1-10")


def check_yes_no(df, column, file_name, errors):
    """Το πεδίο πρέπει να είναι μόνο ΝΑΙ ή ΟΧΙ."""
    allowed = {"ΝΑΙ", "ΟΧΙ"}
    values = df[column].astype(str).str.strip().str.upper()
    wrong = ~values.isin(allowed)
    if wrong.any():
        errors.append(f"{file_name}: η στήλη '{column}' πρέπει να έχει μόνο ΝΑΙ/ΟΧΙ")

def main():
    errors = []

    # Προσπάθεια για άνοιγμα των αρχείων
    try:
        jobs_df = load_csv(JOBS_FILE)
        job_skills_df = load_csv(JOB_SKILLS_FILE)
        candidates_df = load_csv(CANDIDATES_FILE)
        candidate_skills_df = load_csv(CANDIDATE_SKILLS_FILE)
    except Exception as e:
        print("Προέκυψε πρόβλημα στο άνοιγμα των αρχείων:", e)
        return

    # Βασικός έλεγχος στηλών
    check_columns(jobs_df, ["job_id", "title", "overqualified"], "jobs.csv", errors)
    check_columns(job_skills_df, ["job_id", "skill_name", "required_score", "mandatory"], "job_skills.csv", errors)
    check_columns(candidates_df, ["candidate_id", "full_name", "job_id"], "candidates.csv", errors)
    check_columns(candidate_skills_df, ["candidate_id", "skill_name", "candidate_score"], "candidate_skills.csv", errors)

    # Αν λείπουν στήλες, δεν έχει νόημα να συνεχίσουμε
    if errors:
        print("\n--- ΑΠΟΤΕΛΕΣΜΑ ΕΛΕΓΧΟΥ ---")
        for error in errors:
            print("-", error)
        return

    # Κενά πεδία
    check_empty(jobs_df, ["job_id", "title", "overqualified"], "jobs.csv", errors)
    check_empty(job_skills_df, ["job_id", "skill_name", "required_score", "mandatory"], "job_skills.csv", errors)
    check_empty(candidates_df, ["candidate_id", "full_name", "job_id"], "candidates.csv", errors)
    check_empty(candidate_skills_df, ["candidate_id", "skill_name", "candidate_score"], "candidate_skills.csv", errors)

    # Βαθμολογίες
    check_score_range(job_skills_df, "required_score", "job_skills.csv", errors)
    check_score_range(candidate_skills_df, "candidate_score", "candidate_skills.csv", errors)

    # ΝΑΙ / ΟΧΙ πεδία
    check_yes_no(jobs_df, "overqualified", "jobs.csv", errors)
    check_yes_no(job_skills_df, "mandatory", "job_skills.csv", errors)

    # Μαζεύω τα έγκυρα ids για τους βασικούς ελέγχους σύνδεσης
    valid_job_ids = set(jobs_df["job_id"].astype(str).str.strip())
    valid_candidate_ids = set(candidates_df["candidate_id"].astype(str).str.strip())

    job_skill_job_ids = set(job_skills_df["job_id"].astype(str).str.strip())
    candidate_job_ids = set(candidates_df["job_id"].astype(str).str.strip())
    candidate_skill_ids = set(candidate_skills_df["candidate_id"].astype(str).str.strip())

    if not job_skill_job_ids.issubset(valid_job_ids):
        errors.append("job_skills.csv: υπάρχουν job_id που δεν υπάρχουν στο jobs.csv")

    if not candidate_job_ids.issubset(valid_job_ids):
        errors.append("candidates.csv: υπάρχουν job_id που δεν υπάρχουν στο jobs.csv")

    if not candidate_skill_ids.issubset(valid_candidate_ids):
        errors.append("candidate_skills.csv: υπάρχουν candidate_id που δεν υπάρχουν στο candidates.csv")

    # Για κάθε υποψήφιο, βλέπω αν έχουν περαστεί τα σωστά skills της θέσης του
    for _, candidate in candidates_df.iterrows():
        candidate_id = str(candidate["candidate_id"]).strip()
        job_id = str(candidate["job_id"]).strip()

        expected_skills = set(
            job_skills_df[
                job_skills_df["job_id"].astype(str).str.strip() == job_id
            ]["skill_name"].astype(str).str.strip()
        )

        actual_skills = set(
            candidate_skills_df[
                candidate_skills_df["candidate_id"].astype(str).str.strip() == candidate_id
            ]["skill_name"].astype(str).str.strip()
        )

        if expected_skills != actual_skills:
            errors.append(
                f"candidate_id {candidate_id}: τα skills δεν ταιριάζουν με τα skills της θέσης {job_id}"
            )

    print("\n--- ΑΠΟΤΕΛΕΣΜΑ ΕΛΕΓΧΟΥ ---")
    if not errors:
        print("Όλα φαίνονται σωστά, προχωράμε!")
    else:
        for error in errors:
            print("-", error)

if __name__ == "__main__":
    main()
