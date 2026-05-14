# Placeholder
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
        for index, row in job_skills.iterrows()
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
        job_skills_df["job_id"].astype(str).str.stipe() == str(job_id)
    ]
    skill_order = job_skills["skill_name"].astype(str).str.strip().tolist()

    skill_vector = tuple(minimum_requirements[skill] for skill in skill_order) #1 διάνυσμα απαιτούμενων τιμών σε συσχέτιση με τα skills.
    result = []     #note: tuple είναι σταθερή λίστα (χωρίς αλλαγές).

    for cid in passed_ids:    #Θέλω το όνομα του υποψηφίου.
        cand_row = candidates_df[
            candidates_df["candidate_id"].astype(str).str.strip() == cid 
        ]
        full_name = str(cand_row.iloc[0]["full_name"]).strip()

        cand_scores = candidate_skills_df[   #Βαθμολογίες υποψηφίου.
            candidate_skills_df["candidate_id"].astype(str).str.stripe()  == cid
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
    passed_ids, excluded_ids = candidates_requirements( #Αποκλεισμός
        job_id, job_skills_df, candidates_df, candidate_skills_df
    )
    minimum_requirements = apply_overqualified(  #overqualified process
        job_id, passed_ids, jobs_df, job_skills_df, candidate_skills_df
    )
    ranked = rank_candidates(  #κατάταξη κατά αύξουσα σειρα.
        job_id, passed_ids, minimum_requirements, job_skills_df, candidates_df, candidate_skills_df
    )
    return ranked

