# import pandas as pd
# Το pandas δεν χρειάζεται πλέον εδώ, επειδή η φόρτωση CSV γίνεται από το data_manager_test.py.
from math import dist

# ΝΕΟ: Σύνδεση logic_test.py με data_manager_test.py
# Όταν τα αρχεία μετονομαστούν τελικά, το import θα γίνει από data_manager και όχι από data_manager_test.
from data_manager_test import (
    load_jobs,
    load_job_skills,
    load_candidates,
    load_candidate_skills
)

#Διάβασμα αρχείων csv σύμφωνα με τα αρχεία του Νίκου

# JOBS_FILE            = "data/jobs.csv"
# JOB_SKILLS_FILE      = "data/job_skills.csv"
# CANDIDATES_FILE      = "data/candidates.csv"
# CANDIDATE_SKILLS_FILE = "data/candidate_skills.csv"

def load_data():
    # ΠΑΛΙΟ: Το logic_test.py διάβαζε απευθείας τα CSV.
    # jobs_df = pd.read_csv (JOBS_FILE, encoding="utf-8-sig")
    # job_skills_df = pd.read_csv(JOB_SKILLS_FILE, encoding="utf-8-sig")
    # candidates_df = pd.read_csv(CANDIDATES_FILE, encoding="utf-8-sig")
    # candidates_skills_df = pd.read_csv(CANDIDATE_SKILLS_FILE, encoding="utf-8-sig")

    # ΝΕΟ: Τα δεδομένα φορτώνονται από το data_manager_test.py.
    jobs_df = load_jobs()
    job_skills_df = load_job_skills()
    candidates_df = load_candidates()
    candidates_skills_df = load_candidate_skills()

    return jobs_df, job_skills_df, candidates_df, candidates_skills_df

#Αποκλεισμός Υποψηφίων

def candidates_requirements(job_id, job_skills_df, candidates_df, candidates_skills_df):
    job_skills = job_skills_df[
        job_skills_df['job_id'].astype(str).str.strip() == str(job_id)
    ]    #mini note: astype(str) converts to string and str.strip() deletes empty spaces.
    mandatory_skills = job_skills[
        job_skills['mandatory'].astype(str).str.strip().str.upper() == "ΝΑΙ"
    ]
    job_candidates = candidates_df[
        candidates_df['job_id'].astype(str).str.strip() == str(job_id)
    ]

    passed_ids = []    #Επιτυχόντες
    excluded_ids = []   #Αποτυχόντες

    for index, candidate in job_candidates.iterrows(): 
            #iterrows walks through" the DataFrame row by row. Every time it completes one loop, it returns two things: the row number and the row itself with all its data.
        cid = str(candidate['candidate_id']).strip()
        cand_score = candidates_skills_df[
            candidates_skills_df['candidate_id'].astype(str).str.strip() == cid
        ]      #I'm using different variable than the candindates_score. Holds the rows of candidates_skills_df.
        excluded = False

        for index, mskills in mandatory_skills.iterrows():    #Ελέγχω τα skills.
                #changed mandatory to mskills, since madatory already exists.
            skill_name = str(mskills['skill_name']).strip()
            required_score = float(mskills['required_score'])
               #float converts into decimal number to 0.0 and not int.

            match = cand_score[  #Κάνω match τη βαθμολογία στο skill.
                cand_score['skill_name'].astype(str).str.strip() == skill_name
            ]

            if match.empty:     #if no results
                excluded = True
                break   #stop the loop failing the candidate.

            candidate_score = float(match.iloc[0]['candidate_score'])
            #iloc=integer location, by the row and not the number, we can also use .values or. to_list(). (pandas' tutorial)

            if candidate_score < required_score:  #failing candidate
                excluded = True
                break

        if excluded:
            excluded_ids.append(cid)   #add item on the end of list
        else:
            passed_ids.append(cid) 
    return passed_ids, excluded_ids        

#Overqualified
def apply_overqualified(job_id, passed_ids, jobs_df, job_skills_df, candidate_skills_df):
    #πάμε με το 2.a. overqualified = ΝΑΙ
    #Βρίσκω τιμή overqualified από το jobs.csv
    job_row = jobs_df[ 
        jobs_df["job_id"].astype(str).str.strip() == str(job_id)
    ]

    # ΝΕΟ: Προστασία από ανύπαρκτο job_id, ώστε να μη σκάσει στο iloc[0].
    if job_row.empty:
        raise ValueError(f"Δεν βρέθηκε θέση εργασίας με job_id '{job_id}'.")

    overqualified = str(job_row.iloc[0]["overqualified"]).strip().upper()
    #Skills της θέσης
    job_skills = job_skills_df[
        job_skills_df["job_id"].astype(str).str.strip() == str(job_id)
    ]
    #Minimum των τιμών
    minimum_requirements = {
        str(row["skill_name"]).strip(): float(row["required_score"])
        for index, row in job_skills.iterrows()
    }
    if overqualified == "ΝΑΙ" and passed_ids:  #Find max for every skill
        for skill_name in minimum_requirements: #κύκλος για κάθε skill
            # ΠΑΛΙΟ: Ξεκινούσε από 0.0.
            # max_score = 0.0

            # ΝΕΟ: Ξεκινά από την αρχική απαιτούμενη τιμή, ώστε να μη γίνει κατά λάθος 0.0.
            max_score = minimum_requirements[skill_name]

            for cid in passed_ids:  #κύκλος για κάθε υποψήφιο
                cand_scores = candidate_skills_df[
                    candidate_skills_df["candidate_id"].astype(str).str.strip() == cid
                ]
                match = cand_scores[
                    cand_scores["skill_name"].astype(str).str.strip() == skill_name
                ]
                if not match.empty:
                    score = float(match.iloc[0]["candidate_score"])
                    if score > max_score:
                        max_score = score
            minimum_requirements[skill_name] = max_score 
    return minimum_requirements #Αντικαθιστώ minimum score με maximum score. 

#Υπολογισμών Ευκλείδιας Απόστασης 
def rank_candidates(job_id, passed_ids, minimum_requirements, job_skills_df, candidates_df, candidate_skills_df):
    job_skills = job_skills_df[
        job_skills_df["job_id"].astype(str).str.strip() == str(job_id)
    ]
    skill_order = job_skills["skill_name"].astype(str).str.strip().tolist()

    skill_vector = tuple(minimum_requirements[skill] for skill in skill_order) #1 διάνυσμα απαιτούμενων τιμών σε συσχέτιση με τα skills.
    results = []     #note: tuple είναι σταθερή λίστα (χωρίς αλλαγές).

    for cid in passed_ids:    #Θέλω το όνομα του υποψηφίου.
        cand_row = candidates_df[
            candidates_df["candidate_id"].astype(str).str.strip() == cid 
        ]

        # ΝΕΟ: Προστασία από ασυνέπεια στα CSV, ώστε να μη σκάσει στο iloc[0].
        if cand_row.empty:
            raise ValueError(f"Δεν βρέθηκε υποψήφιος με candidate_id '{cid}' στο candidates.csv.")

        full_name = str(cand_row.iloc[0]["full_name"]).strip()

        cand_scores = candidate_skills_df[   #Βαθμολογίες υποψηφίου.
            candidate_skills_df["candidate_id"].astype(str).str.strip()  == cid
        ]

        #2o διάνυσμα για τους υποψήφιους με τις βαθμολογίες τους.
        candidate_vector = [] #θετω λίστα
        for skill_name in skill_order:
            match = cand_scores[
                cand_scores["skill_name"].astype(str).str.strip() == skill_name
            ]
            score = float(match.iloc[0]["candidate_score"]) if not match.empty else 0.0 #ψάχνω τις βαθμολογίες
            candidate_vector.append(score) #προσθέτω στη λίστα ανα βαθμολογία

        candidate_vector = tuple(candidate_vector) #πέρνω σταθερή λίστα

        #Ευκλείδεια απόσταση με math.dist()
        distance = dist(skill_vector, candidate_vector)
        results.append({
            "candidate_id": cid,
            "full_name": full_name,
            "distance": distance
        })
    #Ταξινομώ κατά αύξουσα σειρά και αριθμημένα.
    def get_distance(x):
        return x["distance"]
    results.sort(key=get_distance)
    return results
#ΜΑΙΝ
def get_ranking(job_id):
    jobs_df, job_skills_df, candidates_df, candidate_skills_df = load_data() #Λήψη δεδομένων
    #Αποκλεισμός
    passed_ids, excluded_ids = candidates_requirements( 
        job_id, job_skills_df, candidates_df, candidate_skills_df
    )
    #overqualified process
    minimum_requirements = apply_overqualified(  
        job_id, passed_ids, jobs_df, job_skills_df, candidate_skills_df
    )
    #κατάταξη κατά αύξουσα σειρα.
    ranked = rank_candidates(  
        job_id, passed_ids, minimum_requirements, job_skills_df, candidates_df, candidate_skills_df
    )

    # ΠΑΛΙΟ: Επέστρεφε μόνο την κατάταξη.
    # return ranked

    # ΝΕΟ: Επιστρέφει και τους αποκλεισμένους, ώστε να μπορεί να τους εμφανίσει αργότερα το GUI.
    return ranked, excluded_ids
