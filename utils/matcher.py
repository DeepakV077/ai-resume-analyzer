from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(resume_text, job_desc):
    documents = [resume_text, job_desc]

    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(similarity[0][0] * 100, 2)


def skill_match(resume_skills, job_skills):
    resume_set = set(resume_skills)
    job_set = set(job_skills)

    if not job_set:
        return {
            "match_percentage": 0,
            "common_skills": [],
            "missing_skills": []
        }

    common = resume_set.intersection(job_set)
    missing = job_set - resume_set

    match_percentage = (len(common) / len(job_set)) * 100

    return {
        "match_percentage": round(match_percentage, 2),
        "common_skills": sorted(list(common)),
        "missing_skills": sorted(list(missing))
    }


def final_score(similarity_score, skill_score):
    """
    Combine both scores intelligently
    Weight:
    - 60% semantic/text similarity
    - 40% skill matching
    """

    final = (0.6 * similarity_score) + (0.4 * skill_score)

    return round(final, 2)