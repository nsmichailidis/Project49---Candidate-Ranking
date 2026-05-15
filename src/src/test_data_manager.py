# Δοκιμαστικό αρχείο για το data_manager.py
# Χρησιμοποιείται για να ελέγξουμε ότι οι βασικές συναρτήσεις
# φόρτωσης, προβολής και καταχώρησης δουλεύουν σωστά.

from src.data_manager import (
    load_jobs,
    load_job_skills,
    load_candidates,
    load_candidate_skills,
    get_all_jobs,
    get_job_skills_by_job,
    get_all_candidates,
    get_candidates_by_job,
    get_candidate_skills_by_candidate,
    add_job,
    add_job_skill,
    add_candidate,
    add_candidate_skill
)


def show_basic_data():
    """Εμφανίζει συνοπτικά τα βασικά δεδομένα των 4 CSV."""
    print("\n--- JOBS ---")
    print(load_jobs().head())

    print("\n--- JOB SKILLS ---")
    print(load_job_skills().head())

    print("\n--- CANDIDATES ---")
    print(load_candidates().head())

    print("\n--- CANDIDATE SKILLS ---")
    print(load_candidate_skills().head())


def show_specific_examples():
    """Εμφανίζει παραδείγματα προβολής συγκεκριμένων εγγραφών."""
    print("\n--- ΟΛΕΣ ΟΙ ΘΕΣΕΙΣ ---")
    print(get_all_jobs())

    print("\n--- SKILLS ΘΕΣΗΣ J001 ---")
    print(get_job_skills_by_job("J001"))

    print("\n--- ΟΛΟΙ ΟΙ ΥΠΟΨΗΦΙΟΙ ---")
    print(get_all_candidates())

    print("\n--- ΥΠΟΨΗΦΙΟΙ ΓΙΑ ΤΗ ΘΕΣΗ J001 ---")
    print(get_candidates_by_job("J001"))

    print("\n--- SKILLS ΥΠΟΨΗΦΙΟΥ C001 ---")
    print(get_candidate_skills_by_candidate("C001"))


def test_insert_examples():
    """
    Προαιρετικές δοκιμές καταχώρησης.
    Τις αφήνουμε σχολιασμένες για να μην αλλάζουν κάθε φορά τα CSV.
    Αν θέλεις να δοκιμάσεις εισαγωγή, αφαίρεσε προσωρινά τα σχόλια.
    """
    try:
        # Παράδειγμα νέας θέσης
        # add_job("J004", "Backend Developer", "ΟΧΙ")

        # Παράδειγμα skill για τη νέα θέση
        # add_job_skill("J004", "Python", 8, "ΝΑΙ")
        # add_job_skill("J004", "Django", 7, "ΟΧΙ")

        # Παράδειγμα νέου υποψηφίου
        # add_candidate("C013", "Δοκιμή Υποψηφίου", "J004", "test@example.com", "6900000000")

        # Παράδειγμα skill score για τον νέο υποψήφιο
        # add_candidate_skill("C013", "Python", 9)
        # add_candidate_skill("C013", "Django", 7)

        print("\nΔεν εκτελέστηκε εισαγωγή, γιατί τα παραδείγματα είναι σχολιασμένα.")

    except Exception as e:
        print("\nΣφάλμα κατά την εισαγωγή δεδομένων:")
        print(e)


def main():
    show_basic_data()
    show_specific_examples()
    test_insert_examples()


if __name__ == "__main__":
    main()
