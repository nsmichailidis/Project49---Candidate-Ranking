import tkinter as tk
from tkinter import messagebox

# ---------------------------------------------------------------------------
# ΔΟΜΕΣ ΔΕΔΟΜΕΝΩΝ (Για την αποθήκευση στη μνήμη)
# ---------------------------------------------------------------------------
jobs_database = {}      # Format: { "Τίτλος": {"overqualified": "NAI", "skills": [...] } }
candidates_list = []    # Format: [ {"name": "...", "job": "...", "skills": [...]}, ... ]

# ---------------------------------------------------------------------------
# ΣΥΝΑΡΤΗΣΕΙΣ ΛΕΙΤΟΥΡΓΙΑΣ (Backend Logic)
# ---------------------------------------------------------------------------
def save_job():
    """Αποθηκεύει τη Θέση Εργασίας"""
    title = entry_job_title.get().strip()
    overqualified = entry_overqualified.get().strip().upper()
    skills_text = text_job_skills.get("1.0", tk.END).strip()
    
    if not title or not overqualified or not skills_text:
        messagebox.showwarning("Προσοχή", "Παρακαλώ συμπληρώστε όλα τα πεδία της Θέσης Εργασίας.")
        return
    
    if overqualified not in ["ΝΑΙ", "NΑΙ", "OXI", "ΟΧΙ"]: # Καλύπτει Ελληνικούς/Αγγλικούς χαρακτήρες
        messagebox.showwarning("Προσοχή", "Το πεδίο Overqualified δέχεται μόνο ΝΑΙ ή ΟΧΙ.")
        return

    # Μετατροπή των skills σε λίστα
    skills_lines = [line.strip() for line in skills_text.split('\n') if line.strip()]
    
    jobs_database[title] = {
        "overqualified": overqualified,
        "skills": skills_lines
    }
    
    messagebox.showinfo("Επιτυχία", f"Η θέση '{title}' αποθηκεύτηκε επιτυχώς!")
    update_ranking_display()


def save_candidate():
    """Αποθηκεύει τον Υποψήφιο"""
    name = entry_cand_name.get().strip()
    job_title = entry_cand_job.get().strip()
    skills_text = text_cand_skills.get("1.0", tk.END).strip()
    
    if not name or not job_title or not skills_text:
        messagebox.showwarning("Προσοχή", "Παρακαλώ συμπληρώστε όλα τα πεδία του Υποψηφίου.")
        return
        
    if job_title not in jobs_database:
        messagebox.showwarning("Προσοχή", f"Η θέση εργασίας '{job_title}' δεν υπάρχει. Καταχωρήστε τη πρώτα!")
        return

    skills_lines = [line.strip() for line in skills_text.split('\n') if line.strip()]
    
    candidates_list.append({
        "name": name,
        "job": job_title,
        "skills": skills_lines
    })
    
    messagebox.showinfo("Επιτυχία", f"Ο υποψήφιος '{name}' αποθηκεύτηκε επιτυχώς!")
    
    # Καθαρισμός πεδίων για επόμενη εισαγωγή
    entry_cand_name.delete(0, tk.END)
    text_cand_skills.delete("1.0", tk.END)
    
    update_ranking_display()


def update_ranking_display():
    """Ανανεώνει το κάτω πλαίσιο με την κατάταξη υποψηφίων"""
    text_ranking.config(state=tk.NORMAL) # Επιτρέπουμε το γράψιμο
    text_ranking.delete("1.0", tk.END)
    
    if not jobs_database:
        text_ranking.insert(tk.END, "Δεν υπάρχουν καταχωρημένες θέσεις εργασίας.")
        text_ranking.config(state=tk.DISABLED)
        return

    output = ""
    # Για κάθε θέση εργασίας, εμφανίζουμε τους υποψηφίους της
    for job_title, job_info in jobs_database.items():
        output += f"Στατιστικά / Κατάταξη για τη Θέση: {job_title} (Overqualified: {job_info['overqualified']})\n"
        output += "-" * 80 + "\n"
        
        # Φιλτράρισμα υποψηφίων για τη συγκεκριμένη θέση
        job_candidates = [c for c in candidates_list if c['job'] == job_title]
        
        if not job_candidates:
            output += "   * Δεν υπάρχουν υποψήφιοι για αυτή τη θέση ακόμα.\n\n"
        else:
            # Εδώ μπορείς να βάλεις τον δικό σου αλγόριθμο sorted() αν έχεις σκορ.
            # Προς το παρόν τους δείχνει με τη σειρά εισαγωγής.
            for idx, cand in enumerate(job_candidates, start=1):
                output += f"   {idx}. {cand['name']} | Δεξιότητες: {', '.join(cand['skills'])}\n"
            output += "\n"
            
    text_ranking.insert(tk.END, output)
    text_ranking.config(state=tk.DISABLED) # Κλειδώνουμε το κείμενο ώστε να μην το σβήσει ο χρήστης καταλάθος


# ---------------------------------------------------------------------------
# ΔΗΜΙΟΥΡΓΙΑ GUI (Tkinter)
# ---------------------------------------------------------------------------
root = tk.Tk()
root.title("Project 49 - Candidate Ranking Application")
root.geometry("850x650")
root.configure(bg="#f0f0f0")

# Κεντρικός Τίτλος
label_main_title = tk.Label(root, text="Project 49 – Candidate Ranking Application", font=("Arial", 16, "bold"), bg="#f0f0f0")
label_main_title.pack(pady=(10, 0))

label_subtitle = tk.Label(root, text="Κατάταξη Υποψηφίων για Θέσεις Εργασίας", font=("Arial", 11), bg="#f0f0f0")
label_subtitle.pack(pady=(0, 15))


# === 1. ΠΛΑΙΣΙΟ: ΚΑΤΑΧΩΡΗΣΗ ΘΕΣΗΣ ΕΡΓΑΣΙΑΣ ===
frame_job = tk.LabelFrame(root, text="Καταχώρηση Θέσης Εργασίας", font=("Arial", 10, "bold"), bg="#f0f0f0")
frame_job.pack(fill="x", padx=15, pady=5)

tk.Label(frame_job, text="Τίτλος Θέσης:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=10, pady=5)
entry_job_title = tk.Entry(frame_job, width=40)
entry_job_title.grid(row=0, column=1, sticky="w", padx=10, pady=5)

tk.Label(frame_job, text="Overqualified (ΝΑΙ/ΟΧΙ):", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=10, pady=5)
entry_overqualified = tk.Entry(frame_job, width=20)
entry_overqualified.grid(row=1, column=1, sticky="w", padx=10, pady=5)

tk.Label(frame_job, text="Δεξιότητες Θέσης (μία ανά γραμμή: Δεξιότητα,Βαθμός,Mandatory):", bg="#f0f0f0").grid(row=2, column=0, columnspan=2, sticky="w", padx=10, pady=(5, 2))
text_job_skills = tk.Text(frame_job, height=4, width=80)
text_job_skills.grid(row=3, column=0, columnspan=2, padx=10, pady=5)

btn_save_job = tk.Button(frame_job, text="Αποθήκευση Θέσης", command=save_job, bg="#e1e1e1")
btn_save_job.grid(row=4, column=1, sticky="e", padx=10, pady=5)


# === 2. ΠΛΑΙΣΙΟ: ΚΑΤΑΧΩΡΗΣΗ ΥΠΟΨΗΦΙΟΥ ===
frame_candidate = tk.LabelFrame(root, text="Καταχώρηση Υποψηφίου", font=("Arial", 10, "bold"), bg="#f0f0f0")
frame_candidate.pack(fill="x", padx=15, pady=5)

tk.Label(frame_candidate, text="Ονοματεπώνυμο:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=10, pady=5)
entry_cand_name = tk.Entry(frame_candidate, width=40)
entry_cand_name.grid(row=0, column=1, sticky="w", padx=10, pady=5)

tk.Label(frame_candidate, text="Θέση Εργασίας:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=10, pady=5)
entry_cand_job = tk.Entry(frame_candidate, width=40)
entry_cand_job.grid(row=1, column=1, sticky="w", padx=10, pady=5)

tk.Label(frame_candidate, text="Βαθμολογίες δεξιοτήτων (μία ανά γραμμή: Δεξιότητα,Βαθμός):", bg="#f0f0f0").grid(row=2, column=0, columnspan=2, sticky="w", padx=10, pady=(5, 2))
text_cand_skills = tk.Text(frame_candidate, height=4, width=80)
text_cand_skills.grid(row=3, column=0, columnspan=2, padx=10, pady=5)

btn_save_candidate = tk.Button(frame_candidate, text="Αποθήκευση Υποψηφίου", command=save_candidate, bg="#e1e1e1")
btn_save_candidate.grid(row=4, column=1, sticky="e", padx=10, pady=5)


# === 3. ΠΛΑΙΣΙΟ: ΚΑΤΑΤΑΞΗ ΥΠΟΨΗΦΙΩΝ ===
frame_ranking = tk.LabelFrame(root, text="Κατάταξη Υποψηφίων", font=("Arial", 10, "bold"), bg="#f0f0f0")
frame_ranking.pack(fill="both", expand=True, padx=15, pady=10)

text_ranking = tk.Text(frame_ranking, wrap="word", bg="white")
text_ranking.pack(fill="both", expand=True, padx=10, pady=10)

# Αρχική ενημέρωση του πίνακα κατάταξης
update_ranking_display()

# Εκκίνηση εφαρμογής
root.mainloop()
