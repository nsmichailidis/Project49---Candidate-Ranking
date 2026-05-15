# gui.py

import tkinter as tk
from tkinter import ttk


class CandidateRankingApp:
    """
    Κύρια κλάση του γραφικού περιβάλλοντος.
    Εδώ στήνουμε το βασικό παράθυρο και όλα τα sections της εφαρμογής.
    """

    def __init__(self):
        """
        Αρχικοποίηση της εφαρμογής.
        Δημιουργεί το root window, ρυθμίζει το παράθυρο,
        φτιάχνει τις μεταβλητές και χτίζει όλα τα βασικά frames/widgets.
        """
        self.root = tk.Tk()

        self.configure_window()
        self.create_variables()

        self.build_header()
        self.build_main_frames()

        self.build_job_frame()
        self.build_candidate_frame()
        self.build_ranking_frame()
        self.build_status_bar()

    def configure_window(self):
        """
        Ρυθμίσεις του βασικού παραθύρου:
        - τίτλος
        - αρχικό μέγεθος
        - ελάχιστο μέγεθος
        """
        self.root.title("Project 49 – Candidate Ranking Application")
        self.root.geometry("1200x780")
        self.root.minsize(1000, 700)

    def create_variables(self):
        """
        Δημιουργεί τις βασικές Tkinter μεταβλητές.
        Οι StringVar μάς βοηθούν να συνδέουμε πεδία εισαγωγής και labels
        με δυναμικές τιμές μέσα στο GUI.
        """
        # Μεταβλητές για καταχώρηση θέσης
        self.job_title_var = tk.StringVar()
        self.overqualified_var = tk.StringVar(value="ΟΧΙ")

        # Μεταβλητές για καταχώρηση υποψηφίου
        self.candidate_name_var = tk.StringVar()
        self.candidate_phone_var = tk.StringVar()
        self.selected_job_var = tk.StringVar()

        # Μεταβλητή status bar
        self.status_var = tk.StringVar(value="Κατάσταση: Έτοιμο")

    def build_header(self):
        """
        Χτίζει την επάνω κεφαλίδα της εφαρμογής.
        Εδώ μπαίνει ο τίτλος και ο υπότιτλος του project.
        """
        self.header_frame = tk.Frame(self.root, padx=10, pady=10)
        self.header_frame.pack(fill="x")

        title_label = tk.Label(
            self.header_frame,
            text="Project 49 – Candidate Ranking Application",
            font=("Arial", 20, "bold")
        )
        title_label.pack()

        subtitle_label = tk.Label(
            self.header_frame,
            text="Κατάταξη Υποψηφίων για Θέσεις Εργασίας",
            font=("Arial", 13)
        )
        subtitle_label.pack(pady=(5, 0))

    def build_main_frames(self):
        """
        Χτίζει τα βασικά εξωτερικά frames της εφαρμογής.
        Η λογική είναι:
        - επάνω μέρος με 2 πλαίσια (θέση / υποψήφιος)
        - κάτω μέρος με την κατάταξη
        """
        self.top_frame = tk.Frame(self.root, padx=10, pady=5)
        self.top_frame.pack(fill="both", expand=False)

        self.job_frame = ttk.LabelFrame(
            self.top_frame,
            text="Καταχώρηση Θέσης Εργασίας",
            padding=10
        )
        self.job_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        self.candidate_frame = ttk.LabelFrame(
            self.top_frame,
            text="Καταχώρηση Υποψηφίου",
            padding=10
        )
        self.candidate_frame.pack(side="left", fill="both", expand=True, padx=(5, 0))

        self.ranking_frame = ttk.LabelFrame(
            self.root,
            text="Κατάταξη Υποψηφίων",
            padding=10
        )
        self.ranking_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def build_job_frame(self):
        """
        Χτίζει το αριστερό section για τη θέση εργασίας.
        Περιλαμβάνει:
        - τίτλο θέσης
        - overqualified
        - πίνακα δεξιοτήτων
        - κουμπιά ενεργειών
        """
        # Τίτλος θέσης
        tk.Label(self.job_frame, text="Τίτλος Θέσης:").grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(self.job_frame, textvariable=self.job_title_var, width=35).grid(
            row=0, column=1, sticky="ew", pady=5
        )

        # Overqualified
        tk.Label(self.job_frame, text="Overqualified:").grid(row=1, column=0, sticky="w", pady=5)
        self.overqualified_combo = ttk.Combobox(
            self.job_frame,
            textvariable=self.overqualified_var,
            values=["ΝΑΙ", "ΟΧΙ"],
            state="readonly",
            width=10
        )
        self.overqualified_combo.grid(row=1, column=1, sticky="w", pady=5)

        # Ετικέτα για τον πίνακα δεξιοτήτων
        tk.Label(
            self.job_frame,
            text="Απαιτούμενες Δεξιότητες",
            font=("Arial", 11, "bold")
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 5))

        # Treeview δεξιοτήτων θέσης
        self.job_skills_tree = ttk.Treeview(
            self.job_frame,
            columns=("skill", "score", "mandatory"),
            show="headings",
            height=8
        )
        self.job_skills_tree.heading("skill", text="Δεξιότητα")
        self.job_skills_tree.heading("score", text="Βαθμός (1-10)")
        self.job_skills_tree.heading("mandatory", text="Mandatory")

        self.job_skills_tree.column("skill", width=220)
        self.job_skills_tree.column("score", width=120, anchor="center")
        self.job_skills_tree.column("mandatory", width=100, anchor="center")

        self.job_skills_tree.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=5)

        # Κουμπιά
        buttons_frame = tk.Frame(self.job_frame)
        buttons_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        tk.Button(
            buttons_frame,
            text="Προσθήκη Δεξιότητας",
            command=self.on_add_skill
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Διαγραφή Δεξιότητας",
            command=self.on_delete_skill
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Αποθήκευση Θέσης",
            command=self.on_save_job
        ).pack(side="right", padx=5)

        # Ρυθμίσεις grid για σωστή ανάπτυξη
        self.job_frame.columnconfigure(1, weight=1)
        self.job_frame.rowconfigure(3, weight=1)

    def build_candidate_frame(self):
        """
        Χτίζει το δεξί section για τον υποψήφιο.
        Περιλαμβάνει:
        - ονοματεπώνυμο
        - τηλέφωνο
        - επιλογή θέσης
        - πίνακα βαθμολογιών δεξιοτήτων
        - κουμπιά ενεργειών
        """
        tk.Label(self.candidate_frame, text="Ονοματεπώνυμο:").grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(self.candidate_frame, textvariable=self.candidate_name_var, width=35).grid(
            row=0, column=1, sticky="ew", pady=5
        )

        tk.Label(self.candidate_frame, text="Τηλέφωνο:").grid(row=1, column=0, sticky="w", pady=5)
        tk.Entry(self.candidate_frame, textvariable=self.candidate_phone_var, width=35).grid(
            row=1, column=1, sticky="ew", pady=5
        )

        tk.Label(self.candidate_frame, text="Θέση Εργασίας:").grid(row=2, column=0, sticky="w", pady=5)
        self.job_select_combo = ttk.Combobox(
            self.candidate_frame,
            textvariable=self.selected_job_var,
            values=[],   # εδώ αργότερα θα φορτωθούν οι θέσεις από τα δεδομένα
            state="readonly"
        )
        self.job_select_combo.grid(row=2, column=1, sticky="ew", pady=5)

        tk.Label(
            self.candidate_frame,
            text="Βαθμολογίες Δεξιοτήτων",
            font=("Arial", 11, "bold")
        ).grid(row=3, column=0, columnspan=2, sticky="w", pady=(10, 5))

        self.candidate_skills_tree = ttk.Treeview(
            self.candidate_frame,
            columns=("skill", "score"),
            show="headings",
            height=8
        )
        self.candidate_skills_tree.heading("skill", text="Δεξιότητα")
        self.candidate_skills_tree.heading("score", text="Βαθμός")

        self.candidate_skills_tree.column("skill", width=250)
        self.candidate_skills_tree.column("score", width=100, anchor="center")

        self.candidate_skills_tree.grid(row=4, column=0, columnspan=2, sticky="nsew", pady=5)

        buttons_frame = tk.Frame(self.candidate_frame)
        buttons_frame.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        tk.Button(
            buttons_frame,
            text="Φόρτωση Δεξιοτήτων Θέσης",
            command=self.on_load_job_skills
        ).pack(side="left", padx=5)

        tk.Button(
            buttons_frame,
            text="Αποθήκευση Υποψηφίου",
            command=self.on_save_candidate
        ).pack(side="right", padx=5)

        self.candidate_frame.columnconfigure(1, weight=1)
        self.candidate_frame.rowconfigure(4, weight=1)

    def build_ranking_frame(self):
        """
        Χτίζει το κάτω section της κατάταξης.
        Περιλαμβάνει:
        - κουμπιά φόρτωσης/υπολογισμού
        - πίνακα αποτελεσμάτων
        - πεδίο ενημέρωσης για απορριφθέντες λόγω mandatory
        """
        top_buttons_frame = tk.Frame(self.ranking_frame)
        top_buttons_frame.pack(fill="x", pady=(0, 10))

        tk.Button(
            top_buttons_frame,
            text="Φόρτωση Δεδομένων",
            command=self.on_load_data
        ).pack(side="left", padx=5)

        tk.Button(
            top_buttons_frame,
            text="Υπολογισμός Κατάταξης",
            command=self.on_calculate_ranking
        ).pack(side="left", padx=5)

        tk.Button(
            top_buttons_frame,
            text="Καθαρισμός",
            command=self.on_clear_all
        ).pack(side="left", padx=5)

        # Treeview αποτελεσμάτων
        self.results_tree = ttk.Treeview(
            self.ranking_frame,
            columns=("rank", "candidate", "job", "distance"),
            show="headings",
            height=10
        )
        self.results_tree.heading("rank", text="#")
        self.results_tree.heading("candidate", text="Υποψήφιος")
        self.results_tree.heading("job", text="Θέση")
        self.results_tree.heading("distance", text="Απόσταση")

        self.results_tree.column("rank", width=50, anchor="center")
        self.results_tree.column("candidate", width=250)
        self.results_tree.column("job", width=220)
        self.results_tree.column("distance", width=120, anchor="center")

        self.results_tree.pack(fill="both", expand=True)

        # Label για απορριφθέντες
        self.rejected_label = tk.Label(
            self.ranking_frame,
            text="Απορριφθέντες λόγω mandatory: -",
            anchor="w"
        )
        self.rejected_label.pack(fill="x", pady=(10, 0))

    def build_status_bar(self):
        """
        Χτίζει τη γραμμή κατάστασης στο κάτω μέρος.
        Εκεί θα εμφανίζονται σύντομα μηνύματα προς τον χρήστη.
        """
        self.status_frame = tk.Frame(self.root, bd=1, relief="sunken")
        self.status_frame.pack(side="bottom", fill="x")

        status_label = tk.Label(
            self.status_frame,
            textvariable=self.status_var,
            anchor="w",
            padx=8
        )
        status_label.pack(fill="x")

    # =========================
    # Event handlers / callbacks
    # =========================

    def on_add_skill(self):
        """
        Θα καλείται όταν ο χρήστης πατά 'Προσθήκη Δεξιότητας'.
        Αργότερα εδώ μπορείς να ανοίγεις μικρό popup ή να παίρνεις τιμές
        από βοηθητικά πεδία και να τις προσθέτεις στο Treeview.
        """
        self.status_var.set("Κατάσταση: Προσθήκη δεξιότητας (υπό υλοποίηση)")

    def on_delete_skill(self):
        """
        Θα διαγράφει την επιλεγμένη δεξιότητα από τον πίνακα δεξιοτήτων θέσης.
        """
        self.status_var.set("Κατάσταση: Διαγραφή δεξιότητας (υπό υλοποίηση)")

    def on_save_job(self):
        """
        Θα αποθηκεύει τη θέση εργασίας και τις απαιτούμενες δεξιότητες.
        Εδώ αργότερα θα καλέσεις συναρτήσεις από pandas_data.py.
        """
        self.status_var.set("Κατάσταση: Αποθήκευση θέσης (υπό υλοποίηση)")

    def on_load_job_skills(self):
        """
        Όταν ο χρήστης επιλέξει θέση εργασίας στον υποψήφιο,
        εδώ θα φορτώνονται οι αντίστοιχες δεξιότητες της θέσης
        στον πίνακα βαθμολογιών.
        """
        self.status_var.set("Κατάσταση: Φόρτωση δεξιοτήτων θέσης (υπό υλοποίηση)")

    def on_save_candidate(self):
        """
        Θα αποθηκεύει τον υποψήφιο και τις βαθμολογίες του.
        Εδώ αργότερα θα καλέσεις αποθήκευση δεδομένων.
        """
        self.status_var.set("Κατάσταση: Αποθήκευση υποψηφίου (υπό υλοποίηση)")

    def on_load_data(self):
        """
        Θα φορτώνει δεδομένα από τα CSV και θα ενημερώνει τα widgets
        που χρειάζονται λίστες ή επιλογές.
        """
        self.status_var.set("Κατάσταση: Φόρτωση δεδομένων (υπό υλοποίηση)")

    def on_calculate_ranking(self):
        """
        Θα καλεί τη λογική κατάταξης από το logic.py και θα γεμίζει
        το Treeview των αποτελεσμάτων.
        """
        self.status_var.set("Κατάσταση: Υπολογισμός κατάταξης (υπό υλοποίηση)")

    def on_clear_all(self):
        """
        Θα καθαρίζει προσωρινά πεδία εισαγωγής, πίνακες ή αποτελέσματα,
        ανάλογα με το τι θα αποφασίσετε τελικά στην εφαρμογή.
        """
        self.status_var.set("Κατάσταση: Καθαρισμός (υπό υλοποίηση)")

    def run(self):
        """
        Εκκίνηση του event loop της Tkinter.
        Χωρίς mainloop() το παράθυρο δεν μένει ανοικτό.
        """
        self.root.mainloop()


# Το παρακάτω επιτρέπει να τρέχει το gui.py και μόνο του για δοκιμή.
if __name__ == "__main__":
    app = CandidateRankingApp()
    app.run()# Placeholder
