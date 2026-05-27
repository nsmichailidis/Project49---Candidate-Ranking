import tkinter as tk
from tkinter import ttk

# Υποθέτουμε ότι έχεις τις συναρτήσεις αυτές
def get_ranking(job_id):
    """
    Αυτή η συνάρτηση θα πρέπει να επιστρέφει:
    - μια λίστα με τους υποψηφίους ταξινομημένους κατά σειρά
    - μια λίστα με τα απορριφθέντα IDs
    Για το παράδειγμα, θα δημιουργήσουμε dummy δεδομένα.
    """
    # Dummy δεδομένα
    candidates = [
        {'full_name': 'Γιάννης Παπαδόπουλος', 'distance': 1.2},
        {'full_name': 'Μαρία Νικολάου', 'distance': 2.5},
        {'full_name': 'Κώστας Δρόσος', 'distance': 0.9},
    ]
    # Ταξινόμηση κατά απόσταση
    ranked = sorted(candidates, key=lambda x: x['distance'])
    excluded_ids = ['123', '456']
    return ranked, excluded_ids

# Δημιουργία κύριου παραθύρου
root = tk.Tk()
root.title("Κατάταξη Υποψηφίων")
root.geometry("700x500")

# Πλαίσιο για τα στοιχεία εισαγωγής και κουμπιά
frame_controls = tk.Frame(root)
frame_controls.pack(pady=10)

# Πλαίσιο για τα αποτελέσματα
frame_results = tk.Frame(root)
frame_results.pack(fill="both", expand=True, padx=10, pady=10)

# Περιοχή κειμένου για αποτελέσματα
text_results = tk.Text(frame_results, wrap="word")
text_results.pack(fill="both", expand=True)

# Πεδίο εισαγωγής για το job_id
label_job_id = tk.Label(frame_controls, text="Εισάγετε το job_id για κατάταξη:")
label_job_id.pack(anchor="w", padx=10)

entry_job_id = tk.Entry(frame_controls, width=30)
entry_job_id.pack(anchor="w", padx=10, pady=5)

# Συνάρτηση για τον υπολογισμό και εμφάνιση κατάταξης
def calculate_ranking():
    job_id = entry_job_id.get().strip()
    if not job_id:
        text_results.delete("1.0", tk.END)
        text_results.insert(tk.END, "Παρακαλώ εισάγετε το job_id.\n")
        return
    try:
        ranked, excluded_ids = get_ranking(job_id)
    except Exception as e:
        text_results.delete("1.0", tk.END)
        text_results.insert(tk.END, f"Σφάλμα: {str(e)}")
        return

    # Εμφάνιση αποτελεσμάτων
    text_results.delete("1.0", tk.END)
    text_results.insert(tk.END, f"Κατάταξη για job_id: {job_id}\n")
    text_results.insert(tk.END, "------------------------------\n")
    for idx, candidate in enumerate(ranked, start=1):
        text_results.insert(tk.END, f"{idx}. {candidate['full_name']} - Απόσταση: {candidate['distance']:.2f}\n")
    if excluded_ids:
        text_results.insert(tk.END, "\nΑποκλεισμένοι Υποψήφιοι:\n")
        for cid in excluded_ids:
            text_results.insert(tk.END, f"{cid}\n")

# Κουμπί για τον υπολογισμό
btn_calculate = tk.Button(frame_controls, text="Υπολογισμός Κατάταξης", command=calculate_ranking)
btn_calculate.pack(pady=5)

# Εκκίνηση του GUI
root.mainloop()
