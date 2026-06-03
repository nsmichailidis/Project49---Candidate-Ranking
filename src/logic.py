# Αφού εισάγουμε τις συναρτήσεις από το data_manager.py δεν χρειάζεται
# import pandas as pd
from math import dist

# Σύνδεση logic.py με data_manager.py

from data_manager import (
    load_jobs,
    load_job_skills,
    load_candidates,
    load_candidate_skills
)
#Διάβασμα αρχείων csv σύμφωνα με τα αρχεία του Νίκου
# Αφού εισάγουμε τις συναρτήσεις από το data_manager.py δεν χρειάζονται
# JOBS_FILE            = "data/jobs.csv"
# JOB_SKILLS_FILE      = "data/job_skills.csv"
# CANDIDATES_FILE      = "data/candidates.csv"
# CANDIDATE_SKILLS_FILE = "data/candidate_skills.csv"

# Αλλαγή στη συνάρτηση για να κάνει load τις συναρτήσεις από το data_manager.py
def load_data():
    jobs_df = load_jobs()
    job_skills_df = load_job_skills()
    candidates_df = load_candidates()
    candidate_skills_df = load_candidate_skills()


# 	 Δεν χρειάζεται πλέον να διαβάζει τα csv απευθείας, έχουμε εισάγει τις συναρτήσεις πιο πάνω
#     jobs_df = pd.read_csv (JOBS_FILE, encoding="utf-8-sig")
#     job_skills_df = pd.read_csv(JOB_SKILLS_FILE, encoding="utf-8-sig")
#     candidates_df = pd.read_csv(CANDIDATES_FILE, encoding="utf-8-sig")
#     candidate_skills_df = pd.read_csv(CANDIDATE_SKILLS_FILE, encoding="utf-8-sig")

    return jobs_df, job_skills_df, candidates_df, candidate_skills_df

#Αποκλεισμός Υποψηφίων

def candidates_requirements(job_id, job_skills_df, candidates_df, candidate_skills_df):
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

    for _, candidate in job_candidates.iterrows(): 
            #iterrows walks through" the DataFrame row by row. Every time it completes one loop, it returns two things: the row number and the row itself with all its data.
        cid = str(candidate['candidate_id']).strip()
        cand_score = candidate_skills_df[
            candidate_skills_df['candidate_id'].astype(str).str.strip() == cid
        ]      #I'm using different variable than the candindates_score. Holds the rows of candidate_skills_df.
        excluded = False

        for _, mskills in mandatory_skills.iterrows():    #Ελέγχω τα skills.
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
    overqualified = str(job_row.iloc[0]["overqualified"]).strip().upper()
    #Skills της θέσης
    job_skills = job_skills_df[
        job_skills_df["job_id"].astype(str).str.strip() == str(job_id)
    ]
    #Minimum των τιμών
    minimum_requirements = {
        str(row["skill_name"]).strip(): float(row["required_score"])
        for _, row in job_skills.iterrows()
    }
    if overqualified == "ΝΑΙ" and passed_ids:  #Find max for every skill
        for skill_name in minimum_requirements: #κύκλος για κάθε skill
            max_score = 0.0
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

#Βάζω και τη αρίθμηση, με i = αριθμός θέσης από 0 και r = το στοιχείο της λίστας π.χ. name
    for i, r in enumerate(results):        
        r['rank'] = i + 1
    return results
#ΜΑΙΝ
def get_ranking(job_id):
    jobs_df, job_skills_df, candidates_df, candidate_skills_df = load_data() #Λήψη δεδομένων

     #Προσθέτω να κάνει print μηνυμα όταν δε βρίσκει Job_id αντί να σπάει
    if str(job_id) not in jobs_df['job_id'].astype(str).str.strip().values:
        print(f'Δεν υπάρχει αυτή η θέση, δοκίμασε ξανά.')
        return
    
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
    return ranked

# ──────────────────────────────────────────────────────────────────────────────
# TEST δεν χρειάζεται στο main
# ──────────────────────────────────────────────────────
if __name__ == "__main__":
    job_id_test = input("Δώσε job_id για κατάταξη: ").strip()
    ranked = get_ranking(job_id_test)
    
    print("\n═══════ ΑΠΟΤΕΛΕΣΜΑ ΚΑΤΑΤΑΞΗΣ ═══════")
    if not ranked:
        print("Κανένας υποψήφιος δεν πέρασε τον έλεγχο.")
    else:
        for r in ranked:
            print(f"  #{r['rank']}  {r['full_name']:<25}  απόσταση: {r['distance']:.4f}")
