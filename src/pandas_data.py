import pandas as pd


def load_jobs(file_path="data/jobs.csv"):
    return pd.read_csv(file_path)


def load_candidates(file_path="data/candidates.csv"):
    return pd.read_csv(file_path)


def basic_info(df, name):
    print(f"\n--- {name} ---")
    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    print(df.head())


def check_missing_values(df, name):
    print(f"\nMissing values in {name}:")
    print(df.isnull().sum())


def check_candidate_job_ids(candidates_df, jobs_df):
    valid_job_ids = set(jobs_df["job_id"])
    candidate_job_ids = set(candidates_df["job_id"])
    invalid_ids = candidate_job_ids - valid_job_ids

    print("\nJob ID check:")
    if not invalid_ids:
        print("All candidate job_id values are valid.")
    else:
        print("Invalid job_id values found:", invalid_ids)


def main():
    jobs_df = load_jobs()
    candidates_df = load_candidates()

    basic_info(jobs_df, "Jobs")
    basic_info(candidates_df, "Candidates")

    check_missing_values(jobs_df, "Jobs")
    check_missing_values(candidates_df, "Candidates")

    check_candidate_job_ids(candidates_df, jobs_df)


if __name__ == "__main__":
    main()
