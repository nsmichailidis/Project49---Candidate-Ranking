import pandas as pd

# Διαδρομές των 4 αρχείων CSV
JOBS_FILE = "data/jobs.csv"
JOB_SKILLS_FILE = "data/job_skills.csv"
CANDIDATES_FILE = "data/candidates.csv"
CANDIDATE_SKILLS_FILE = "data/candidate_skills.csv"


# Φόρτωση ενός CSV σε DataFrame
def load_csv(file_path):
    return pd.read_csv(file_path, encoding="utf-8-sig")


# Έλεγχος ότι υπάρχουν οι απαιτούμενες στήλες
def check_columns(df, required_columns, file_name, errors):
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        errors.append(f"{file_name}: λείπουν οι στήλες {missing}")


# Έλεγχος για κενές τιμές σε βασικές στήλες
def check_empty(df, columns, file_name, errors):
    for col in columns:
        empty = df[col].isna() | (df[col].astype(str).str.strip() == "")
        if empty.any():
            errors.append(f"{file_name}: η στήλη '{col}' έχει κενές τιμές")


# Έλεγχος ότι οι βαθμολογίες είναι από 1 έως 10
def check_score_range(df, column, file_name, errors):
    values = pd.to_numeric(df[column], errors="coerce")
    invalid = values.isna() | (values < 1) | (values > 10)
    if invalid.any():
        errors.append(f"{file_name}: η στήλη '{column}' πρέπει να έχει μόνο τιμές 1-10")


# Έλεγχος ότι μια στήλη έχει μόνο τιμές ΝΑΙ / ΟΧΙ
def check_yes_no(df, column, file_name, errors):
    valid = {"ΝΑΙ", "ΟΧΙ"}
    values = df[column].astype(str).str.strip().str.upper()
    invalid = ~values.isin(valid)
    if invalid.any():
        errors.append(f"{file_name}: η στήλη '{column}' πρέπει να έχει μόνο ΝΑΙ/ΟΧΙ")


def main():
    # Λίστα όπου θα αποθηκεύονται όλα τα σφάλματα
    errors = []

    # Προσπάθεια φόρτωσης των 4 CSV
    try:
        jobs_df = load_csv(JOBS_FILE)
        job_skills_df = load_csv(JOB_SKILLS_FILE)
        candidates_df = load_csv(CANDIDATES_FILE)
        candidate_skills_df = load_csv(CANDIDATE_SKILLS_FILE)
    except Exception as e:
        print("Σφάλμα φόρτωσης αρχείων:", e)
        return

    # Έλεγχος ότι κάθε αρχείο έχει τις σωστές στήλες
    check_columns(
        jobs_df,
        ["job_id", "title", "overqualified"],
        "jobs.csv",
        errors
    )
    check_columns(
        job_skills_df,
        ["job_id", "skill_name", "required_score", "mandatory"],
        "job_skills.csv",
        errors
    )
    check_columns(
        candidates_df,
        ["candidate_id", "full_name", "job_id"],
        "candidates.csv",
        errors
    )
    check_columns(
        candidate_skills_df,
        ["candidate_id", "skill_name", "candidate_score"],
        "candidate_skills.csv",
        errors
    )

    # Αν λείπουν στήλες, σταματάμε εδώ
    if errors:
        print("\n--- ΑΠΟΤΕΛΕΣΜΑ ΕΛΕΓΧΟΥ ---")
        for error in errors:
            print("-", error)
        return

    # Έλεγχος για κενά πεδία στα βασικά δεδομένα
    check_empty(jobs_df, ["job_id", "title", "overqualified"], "jobs.csv", errors)
    check_empty(job_skills_df, ["job_id", "skill_name", "required_score", "mandatory"], "job_skills.csv", errors)
    check_empty(candidates_df, ["candidate_id", "full_name", "job_id"], "candidates.csv", errors)
    check_empty(candidate_skills_df, ["candidate_id", "skill_name", "candidate_score"], "candidate_skills.csv", errors)

    # Έλεγχος ότι οι βαθμολογίες είναι στην κλίμακα 1-10
    check_score_range(job_skills_df, "required_score", "job_skills.csv", errors)
    check_score_range(candidate_skills_df, "candidate_score", "candidate_skills.csv", errors)

    # Έλεγχος ότι τα πεδία mandatory / overqualified είναι ΝΑΙ ή ΟΧΙ
    check_yes_no(jobs_df, "overqualified", "jobs.csv", errors)
    check_yes_no(job_skills_df, "mandatory", "job_skills.csv", errors)

    # Δημιουργία συνόλων έγκυρων IDs για διασταύρωση μεταξύ των αρχείων
    valid_job_ids = set(jobs_df["job_id"].astype(str).str.strip())
    valid_candidate_ids = set(candidates_df["candidate_id"].astype(str).str.strip())

    job_skills_job_ids = set(job_skills_df["job_id"].astype(str).str.strip())
    candidates_job_ids = set(candidates_df["job_id"].astype(str).str.strip())
    candidate_skills_candidate_ids = set(candidate_skills_df["candidate_id"].astype(str).str.strip())

    # Έλεγχος ότι όλα τα job_id του job_skills.csv υπάρχουν στο jobs.csv
    if not job_skills_job_ids.issubset(valid_job_ids):
        errors.append("job_skills.csv: υπάρχουν job_id που δεν υπάρχουν στο jobs.csv")

    # Έλεγχος ότι όλα τα job_id του candidates.csv υπάρχουν στο jobs.csv
    if not candidates_job_ids.issubset(valid_job_ids):
        errors.append("candidates.csv: υπάρχουν job_id που δεν υπάρχουν στο jobs.csv")

    # Έλεγχος ότι όλα τα candidate_id του candidate_skills.csv υπάρχουν στο candidates.csv
    if not candidate_skills_candidate_ids.issubset(valid_candidate_ids):
        errors.append("candidate_skills.csv: υπάρχουν candidate_id που δεν υπάρχουν στο candidates.csv")

    # Για κάθε υποψήφιο ελέγχεται αν έχει ακριβώς τα skills της θέσης του
    for _, candidate in candidates_df.iterrows():
        candidate_id = str(candidate["candidate_id"]).strip()
        job_id = str(candidate["job_id"]).strip()

        # Skills που απαιτεί η θέση
        expected_skills = set(
            job_skills_df[
                job_skills_df["job_id"].astype(str).str.strip() == job_id
            ]["skill_name"].astype(str).str.strip()
        )

        # Skills που έχουν καταχωρηθεί για τον υποψήφιο
        actual_skills = set(
            candidate_skills_df[
                candidate_skills_df["candidate_id"].astype(str).str.strip() == candidate_id
            ]["skill_name"].astype(str).str.strip()
        )

        # Αν δεν ταιριάζουν ακριβώς, υπάρχει πρόβλημα στα δεδομένα
        if expected_skills != actual_skills:
            errors.append(
                f"candidate_id {candidate_id}: τα skills δεν ταιριάζουν με τα skills της θέσης {job_id}"
            )

    # Εμφάνιση τελικού αποτελέσματος
    print("\n--- ΑΠΟΤΕΛΕΣΜΑ ΕΛΕΓΧΟΥ ---")
    if not errors:
        print("Όλα τα CSV είναι σωστά.")
    else:
        for error in errors:
            print("-", error)


# Εκτέλεση του προγράμματος
if __name__ == "__main__":
    main()
