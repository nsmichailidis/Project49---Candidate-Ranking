# gui.py
# Εισάγουμε τη βασική βιβλιοθήκη tkinter.
import tkinter as tk

# ------------------------------
# Συναρτήσεις - handlers
# ------------------------------

# Η συνάρτηση αυτή θα καλείται όταν πατιέται το κουμπί αποθήκευσης θέσης.
def save_job():
    # Παίρνουμε το κείμενο από το πεδίο του τίτλου θέσης.
    job_title = entry_job_title.get()

    # Παίρνουμε το κείμενο από το πεδίο overqualified.
    overqualified = entry_overqualified.get()

    # Παίρνουμε όλες τις δεξιότητες από το μεγάλο textbox.
    skills_text = text_job_skills.get("1.0", tk.END)

    # Ενημερώνουμε το κάτω πλαίσιο αποτελεσμάτων με προσωρινό μήνυμα.
    text_results.delete("1.0", tk.END)
    text_results.insert(
        tk.END,
        f"Προσωρινή αποθήκευση θέσης:\n"
        f"Τίτλος: {job_title}\n"
        f"Overqualified: {overqualified}\n"
        f"Δεξιότητες:\n{skills_text}"
    )

# Η συνάρτηση αυτή θα καλείται όταν πατιέται το κουμπί αποθήκευσης υποψηφίου.
def save_candidate():
    # Παίρνουμε το ονοματεπώνυμο του υποψηφίου.
    candidate_name = entry_candidate_name.get()

    # Παίρνουμε τη θέση για την οποία γίνεται η αίτηση.
    candidate_job = entry_candidate_job.get()

    # Παίρνουμε τις βαθμολογίες δεξιοτήτων από το textbox.
    candidate_skills = text_candidate_skills.get("1.0", tk.END)

    # Καθαρίζουμε προσωρινά το textbox αποτελεσμάτων.
    text_results.delete("1.0", tk.END)

    # Εμφανίζουμε προσωρινό μήνυμα.
    text_results.insert(
        tk.END,
        f"Προσωρινή αποθήκευση υποψηφίου:\n"
        f"Όνομα: {candidate_name}\n"
        f"Θέση: {candidate_job}\n"
        f"Βαθμολογίες:\n{candidate_skills}"
    )

# Η συνάρτηση αυτή θα καλείται όταν πατιέται το κουμπί κατάταξης.
def calculate_ranking():
    # Καθαρίζουμε το πλαίσιο αποτελεσμάτων.
    text_results.delete("1.0", tk.END)

    # Βάζουμε ψεύτικο αποτέλεσμα μόνο για να φανεί η μορφή.
    text_results.insert(
        tk.END,
        "Κατάταξη Υποψηφίων\n"
        "-------------------\n"
        "1. Μαρία Ιωάννου - Απόσταση: 0.82\n"
        "2. Γιώργος Παπαδόπουλος - Απόσταση: 1.73\n"
        "3. Ελένη Δημητρίου - Απόσταση: 2.45\n"
    )

# Η συνάρτηση αυτή καθαρίζει όλα τα πεδία.
def clear_all():
    # Καθαρίζουμε το πεδίο τίτλου θέσης.
    entry_job_title.delete(0, tk.END)

    # Καθαρίζουμε το πεδίο overqualified.
    entry_overqualified.delete(0, tk.END)

    # Καθαρίζουμε το textbox δεξιοτήτων θέσης.
    text_job_skills.delete("1.0", tk.END)

    # Καθαρίζουμε το πεδίο ονόματος υποψηφίου.
    entry_candidate_name.delete(0, tk.END)

    # Καθαρίζουμε το πεδίο θέσης υποψηφίου.
    entry_candidate_job.delete(0, tk.END)

    # Καθαρίζουμε το textbox δεξιοτήτων υποψηφίου.
    text_candidate_skills.delete("1.0", tk.END)

    # Καθαρίζουμε και το textbox αποτελεσμάτων.
    text_results.delete("1.0", tk.END)

# ------------------------------
# Βασικό παράθυρο
# ------------------------------

# Δημιουργούμε το βασικό παράθυρο της εφαρμογής.
root = tk.Tk()

# Ορίζουμε τον τίτλο του παραθύρου.
root.title("Project 49 - Candidate Ranking Application")

# Ορίζουμε μέγεθος παραθύρου.
root.geometry("900x700")

# ------------------------------
# Κεφαλίδα
# ------------------------------

# Δημιουργούμε ένα frame για την επάνω κεφαλίδα.
frame_header = tk.Frame(root, padx=10, pady=10)

# Τοποθετούμε το frame στην κορυφή του παραθύρου.
frame_header.pack(fill="x")

# Δημιουργούμε την κύρια επικεφαλίδα.
label_title = tk.Label(
    frame_header,
    text="Project 49 – Candidate Ranking Application",
    font=("Arial", 18, "bold")
)

# Τοποθετούμε την κύρια επικεφαλίδα.
label_title.pack()

# Δημιουργούμε υπότιτλο.
label_subtitle = tk.Label(
    frame_header,
    text="Κατάταξη Υποψηφίων για Θέσεις Εργασίας",
    font=("Arial", 12)
)

# Τοποθετούμε τον υπότιτλο.
label_subtitle.pack()

# ------------------------------
# Ενότητα θέσης εργασίας
# ------------------------------

# Δημιουργούμε πλαίσιο για την καταχώρηση θέσης.
frame_job = tk.LabelFrame(root, text="Καταχώρηση Θέσης Εργασίας", padx=10, pady=10)

# Τοποθετούμε το πλαίσιο.
frame_job.pack(fill="x", padx=10, pady=5)

# Label για τίτλο θέσης.
label_job_title = tk.Label(frame_job, text="Τίτλος Θέσης:")

# Τοποθέτηση label.
label_job_title.grid(row=0, column=0, sticky="w")

# Entry για τίτλο θέσης.
entry_job_title = tk.Entry(frame_job, width=40)

# Τοποθέτηση entry.
entry_job_title.grid(row=0, column=1, sticky="w", padx=5, pady=5)

# Label για overqualified.
label_overqualified = tk.Label(frame_job, text="Overqualified (ΝΑΙ/ΟΧΙ):")

# Τοποθέτηση label.
label_overqualified.grid(row=1, column=0, sticky="w")

# Entry για overqualified.
entry_overqualified = tk.Entry(frame_job, width=20)

# Τοποθέτηση entry.
entry_overqualified.grid(row=1, column=1, sticky="w", padx=5, pady=5)

# Label οδηγιών για δεξιότητες.
label_job_skills = tk.Label(
    frame_job,
    text="Δεξιότητες θέσης (μία ανά γραμμή: Δεξιότητα,Βαθμός,Mandatory)"
)

# Τοποθέτηση label.
label_job_skills.grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 5))

# Textbox για δεξιότητες θέσης.
text_job_skills = tk.Text(frame_job, height=6, width=70)

# Τοποθέτηση textbox.
text_job_skills.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

# Κουμπί αποθήκευσης θέσης.
button_save_job = tk.Button(frame_job, text="Αποθήκευση Θέσης", command=save_job)

# Τοποθέτηση κουμπιού.
button_save_job.grid(row=4, column=1, sticky="e", pady=5)

# ------------------------------
# Ενότητα υποψηφίου
# ------------------------------

# Δημιουργούμε πλαίσιο για την καταχώρηση υποψηφίου.
frame_candidate = tk.LabelFrame(root, text="Καταχώρηση Υποψηφίου", padx=10, pady=10)

# Τοποθετούμε το πλαίσιο.
frame_candidate.pack(fill="x", padx=10, pady=5)

# Label για όνομα υποψηφίου.
label_candidate_name = tk.Label(frame_candidate, text="Ονοματεπώνυμο:")

# Τοποθέτηση label.
label_candidate_name.grid(row=0, column=0, sticky="w")

# Entry για όνομα υποψηφίου.
entry_candidate_name = tk.Entry(frame_candidate, width=40)

# Τοποθέτηση entry.
entry_candidate_name.grid(row=0, column=1, sticky="w", padx=5, pady=5)

# Label για θέση υποψηφίου.
label_candidate_job = tk.Label(frame_candidate, text="Θέση Εργασίας:")

# Τοποθέτηση label.
label_candidate_job.grid(row=1, column=0, sticky="w")

# Entry για θέση υποψηφίου.
entry_candidate_job = tk.Entry(frame_candidate, width=40)

# Τοποθέτηση entry.
entry_candidate_job.grid(row=1, column=1, sticky="w", padx=5, pady=5)

# Label οδηγιών για δεξιότητες υποψηφίου.
label_candidate_skills = tk.Label(
    frame_candidate,
    text="Βαθμολογίες δεξιοτήτων (μία ανά γραμμή: Δεξιότητα,Βαθμός)"
)

# Τοποθέτηση label.
label_candidate_skills.grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 5))

# Textbox για βαθμολογίες δεξιοτήτων.
text_candidate_skills = tk.Text(frame_candidate, height=6, width=70)

# Τοποθέτηση textbox.
text_candidate_skills.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

# Κουμπί αποθήκευσης υποψηφίου.
button_save_candidate = tk.Button(
    frame_candidate,
    text="Αποθήκευση Υποψηφίου",
    command=save_candidate
)

# Τοποθέτηση κουμπιού.
button_save_candidate.grid(row=4, column=1, sticky="e", pady=5)

# ------------------------------
# Ενότητα κατάταξης
# ------------------------------

# Δημιουργούμε πλαίσιο για την κατάταξη.
frame_ranking = tk.LabelFrame(root, text="Κατάταξη Υποψηφίων", padx=10, pady=10)

# Τοποθετούμε το πλαίσιο.
frame_ranking.pack(fill="both", expand=True, padx=10, pady=5)

# Δημιουργούμε υπο-πλαίσιο για τα κουμπιά.
frame_buttons = tk.Frame(frame_ranking)

# Τοποθέτηση του frame κουμπιών.
frame_buttons.pack(fill="x", pady=5)

# Κουμπί υπολογισμού κατάταξης.
button_calculate = tk.Button(
    frame_buttons,
    text="Υπολογισμός Κατάταξης",
    command=calculate_ranking
)

# Τοποθέτηση κουμπιού.
button_calculate.pack(side="left", padx=5)

# Κουμπί καθαρισμού.
button_clear = tk.Button(
    frame_buttons,
    text="Καθαρισμός Όλων",
    command=clear_all
)

# Τοποθέτηση κουμπιού.
button_clear.pack(side="left", padx=5)

# Label για τα αποτελέσματα.
label_results = tk.Label(frame_ranking, text="Αποτελέσματα:")

# Τοποθέτηση label.
label_results.pack(anchor="w", pady=(10, 5))

# Textbox για να φαίνεται η κατάταξη.
text_results = tk.Text(frame_ranking, height=12, width=80)

# Τοποθέτηση textbox.
text_results.pack(fill="both", expand=True)


# ------------------------------
# Εκκίνηση εφαρμογής
# ------------------------------

# Ξεκινάμε τον βρόχο γεγονότων της Tkinter.
root.mainloop()
