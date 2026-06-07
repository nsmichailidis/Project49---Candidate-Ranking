import re
import tkinter as tk
from tkinter import messagebox

from logic import get_ranking
from data_manager import (
    get_all_jobs,
    get_job_skills_by_job,
    get_all_candidates,
    add_job,
    add_job_skill,
    add_candidate,
    add_candidate_skill,
)


# βρίσκω το επόμενο id, πχ J001 ή C001
def next_id(prefix, values):
    numbers = []

    for value in values:
        value = str(value).strip()
        match = re.fullmatch(rf"{prefix}(\d+)", value)
        if match:
            numbers.append(int(match.group(1)))

    if not numbers:
        return f"{prefix}001"

    return f"{prefix}{max(numbers) + 1:03d}"


# χωρίζω τις γραμμές που γράφει ο χρήστης στα textboxes
def split_lines(text_value, parts_count):
    rows = []

    for raw_line in text_value.splitlines():
        line = raw_line.strip()

        if line == "":
            continue

        parts = [part.strip() for part in line.split(",")]

        if len(parts) != parts_count:
            raise ValueError(
                f"Λάθος μορφή στη γραμμή: '{line}'\n"
                f"Πρέπει να έχει {parts_count} τιμές χωρισμένες με κόμμα."
            )

        rows.append(parts)

    return rows


def save_job():
    title = entry_job_title.get().strip()
    overqualified = entry_overqualified.get().strip().upper()
    skills_text = text_job_skills.get("1.0", tk.END).strip()

    if title == "" or overqualified == "" or skills_text == "":
        messagebox.showwarning(
            "Προσοχή",
            "Συμπλήρωσε πρώτα όλα τα πεδία της θέσης."
        )
        return

    try:
        jobs_df = get_all_jobs()

        existing_titles = (
            jobs_df["title"]
            .astype(str)
            .str.strip()
            .str.casefold()
            .tolist()
        )

        if title.casefold() in existing_titles:
            raise ValueError("Υπάρχει ήδη θέση με αυτόν τον τίτλο.")

        skill_rows = split_lines(skills_text, 3)

        used_skills = set()
        for skill_name, required_score, mandatory in skill_rows:
            key = skill_name.casefold()

            if key in used_skills:
                raise ValueError(f"Η δεξιότητα '{skill_name}' γράφτηκε δύο φορές.")

            used_skills.add(key)

        job_id = next_id("J", jobs_df["job_id"].tolist())

        add_job(job_id, title, overqualified)

        for skill_name, required_score, mandatory in skill_rows:
            add_job_skill(job_id, skill_name, required_score, mandatory)

        entry_job_title.delete(0, tk.END)
        entry_overqualified.delete(0, tk.END)
        text_job_skills.delete("1.0", tk.END)

        # για να μη το ξαναγράφω μετά στον υποψήφιο
        entry_candidate_job.delete(0, tk.END)
        entry_candidate_job.insert(0, job_id)

        entry_ranking_job.delete(0, tk.END)
        entry_ranking_job.insert(0, job_id)

        messagebox.showinfo(
            "ΟΚ",
            f"Η θέση αποθηκεύτηκε.\nJob ID: {job_id}"
        )

    except Exception as e:
        messagebox.showerror("Σφάλμα", str(e))


def save_candidate():
    full_name = entry_candidate_name.get().strip()
    job_id = entry_candidate_job.get().strip()
    skills_text = text_candidate_skills.get("1.0", tk.END).strip()

    if full_name == "" or job_id == "" or skills_text == "":
        messagebox.showwarning(
            "Προσοχή",
            "Συμπλήρωσε πρώτα όλα τα πεδία του υποψηφίου."
        )
        return

    try:
        jobs_df = get_all_jobs()
        valid_job_ids = jobs_df["job_id"].astype(str).str.strip().tolist()

        if job_id not in valid_job_ids:
            raise ValueError("Το job_id δεν υπάρχει.")

        job_skills_df = get_job_skills_by_job(job_id)
        valid_skills = set(
            job_skills_df["skill_name"]
            .astype(str)
            .str.strip()
            .str.casefold()
            .tolist()
        )

        candidate_rows = split_lines(skills_text, 2)

        used_skills = set()
        for skill_name, candidate_score in candidate_rows:
            key = skill_name.casefold()

            if key not in valid_skills:
                raise ValueError(
                    f"Η δεξιότητα '{skill_name}' δεν ανήκει στη θέση '{job_id}'."
                )

            if key in used_skills:
                raise ValueError(f"Η δεξιότητα '{skill_name}' γράφτηκε δύο φορές.")

            used_skills.add(key)

        candidates_df = get_all_candidates()
        candidate_id = next_id("C", candidates_df["candidate_id"].tolist())

        add_candidate(candidate_id, full_name, job_id)

        for skill_name, candidate_score in candidate_rows:
            add_candidate_skill(candidate_id, skill_name, candidate_score)

        entry_candidate_name.delete(0, tk.END)
        text_candidate_skills.delete("1.0", tk.END)

        entry_ranking_job.delete(0, tk.END)
        entry_ranking_job.insert(0, job_id)

        messagebox.showinfo(
            "ΟΚ",
            f"Ο υποψήφιος αποθηκεύτηκε.\nCandidate ID: {candidate_id}"
        )

    except Exception as e:
        messagebox.showerror("Σφάλμα", str(e))


def calculate_ranking():
    job_id = entry_ranking_job.get().strip()
    text_results.delete("1.0", tk.END)

    if job_id == "":
        text_results.insert(tk.END, "Γράψε πρώτα job_id.\n")
        return

    try:
        jobs_df = get_all_jobs()
        valid_job_ids = jobs_df["job_id"].astype(str).str.strip().tolist()

        if job_id not in valid_job_ids:
            raise ValueError("Το job_id δεν υπάρχει.")

        row = jobs_df[jobs_df["job_id"].astype(str).str.strip() == job_id].iloc[0]
        title = str(row["title"]).strip()

        ranked = get_ranking(job_id) or []

        text_results.insert(tk.END, f"Κατάταξη για τη θέση: {title} ({job_id})\n")
        text_results.insert(tk.END, "-" * 60 + "\n")

        if not ranked:
            text_results.insert(tk.END, "Δεν υπάρχουν υποψήφιοι για κατάταξη.\n")
            return

        for item in ranked:
            text_results.insert(
                tk.END,
                f"{item['rank']}. {item['full_name']} - Απόσταση: {item['distance']:.6f}\n"
            )

    except Exception as e:
        text_results.insert(tk.END, f"Σφάλμα:\n{e}")


def clear_all():
    entry_job_title.delete(0, tk.END)
    entry_overqualified.delete(0, tk.END)
    text_job_skills.delete("1.0", tk.END)

    entry_candidate_name.delete(0, tk.END)
    entry_candidate_job.delete(0, tk.END)
    text_candidate_skills.delete("1.0", tk.END)

    entry_ranking_job.delete(0, tk.END)
    text_results.delete("1.0", tk.END)


root = tk.Tk()
root.title("Project 49 - Candidate Ranking Application")
root.geometry("900x700")

tk.Label(
    root,
    text="Project 49 - Candidate Ranking Application",
    font=("Arial", 16, "bold")
).pack(pady=(10, 0))

tk.Label(
    root,
    text="Κατάταξη Υποψηφίων για Θέσεις Εργασίας",
    font=("Arial", 11)
).pack(pady=(0, 12))


# ---------------- Θέση ----------------
frame_job = tk.LabelFrame(root, text="1. Καταχώρηση Θέσης Εργασίας", padx=10, pady=10)
frame_job.pack(fill="x", padx=12, pady=5)

tk.Label(frame_job, text="Τίτλος Θέσης:").grid(row=0, column=0, sticky="w", padx=5, pady=4)
entry_job_title = tk.Entry(frame_job, width=40)
entry_job_title.grid(row=0, column=1, sticky="w", padx=5, pady=4)

tk.Label(frame_job, text="Overqualified (ΝΑΙ/ΟΧΙ):").grid(row=1, column=0, sticky="w", padx=5, pady=4)
entry_overqualified = tk.Entry(frame_job, width=20)
entry_overqualified.grid(row=1, column=1, sticky="w", padx=5, pady=4)

tk.Label(
    frame_job,
    text="Δεξιότητες θέσης (μία ανά γραμμή: Δεξιότητα,Βαθμός,Mandatory):"
).grid(row=2, column=0, columnspan=2, sticky="w", padx=5, pady=(8, 2))

text_job_skills = tk.Text(frame_job, height=5, width=80)
text_job_skills.grid(row=3, column=0, columnspan=2, padx=5, pady=4)

tk.Button(
    frame_job,
    text="Αποθήκευση Θέσης",
    command=save_job
).grid(row=4, column=1, sticky="e", padx=5, pady=4)


# ---------------- Υποψήφιος ----------------
frame_candidate = tk.LabelFrame(root, text="2. Καταχώρηση Υποψηφίου", padx=10, pady=10)
frame_candidate.pack(fill="x", padx=12, pady=5)

tk.Label(frame_candidate, text="Ονοματεπώνυμο:").grid(row=0, column=0, sticky="w", padx=5, pady=4)
entry_candidate_name = tk.Entry(frame_candidate, width=40)
entry_candidate_name.grid(row=0, column=1, sticky="w", padx=5, pady=4)

tk.Label(frame_candidate, text="Job ID θέσης:").grid(row=1, column=0, sticky="w", padx=5, pady=4)
entry_candidate_job = tk.Entry(frame_candidate, width=20)
entry_candidate_job.grid(row=1, column=1, sticky="w", padx=5, pady=4)

tk.Label(
    frame_candidate,
    text="Βαθμολογίες δεξιοτήτων (μία ανά γραμμή: Δεξιότητα,Βαθμός):"
).grid(row=2, column=0, columnspan=2, sticky="w", padx=5, pady=(8, 2))

text_candidate_skills = tk.Text(frame_candidate, height=5, width=80)
text_candidate_skills.grid(row=3, column=0, columnspan=2, padx=5, pady=4)

tk.Button(
    frame_candidate,
    text="Αποθήκευση Υποψηφίου",
    command=save_candidate
).grid(row=4, column=1, sticky="e", padx=5, pady=4)


# ---------------- Κατάταξη ----------------
frame_ranking = tk.LabelFrame(root, text="3. Κατάταξη Υποψηφίων", padx=10, pady=10)
frame_ranking.pack(fill="both", expand=True, padx=12, pady=5)

top_rank = tk.Frame(frame_ranking)
top_rank.pack(fill="x", pady=(0, 6))

tk.Label(top_rank, text="Job ID για κατάταξη:").pack(side="left", padx=(0, 6))
entry_ranking_job = tk.Entry(top_rank, width=20)
entry_ranking_job.pack(side="left")

tk.Button(
    top_rank,
    text="Υπολογισμός Κατάταξης",
    command=calculate_ranking
).pack(side="left", padx=8)

tk.Button(
    top_rank,
    text="Καθαρισμός Όλων",
    command=clear_all
).pack(side="left")

text_results = tk.Text(frame_ranking, height=14, width=80)
text_results.pack(fill="both", expand=True)

root.mainloop()
