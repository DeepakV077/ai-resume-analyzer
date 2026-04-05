from utils.parser import extract_text_from_pdf
from utils.nlp import extract_skills
from utils.matcher import calculate_similarity, skill_match, final_score

resume_text = extract_text_from_pdf("data/Deepak_Resume1.pdf")

job_desc = """Role: Software Engineer (Entry Level)

Minimum Qualifications:
- Bachelor’s degree in Computer Science or related field
- Strong knowledge of data structures and algorithms
- Experience in one or more programming languages (Python, Java, C++)
- Understanding of operating systems, networking, and databases

Preferred Qualifications:
- Experience with machine learning or artificial intelligence
- Familiarity with backend development and RESTful APIs
- Knowledge of distributed systems and cloud computing
- Experience with version control systems like Git

Responsibilities:
- Design, develop, test, and maintain scalable software systems
- Work on large-scale distributed systems handling massive data
- Collaborate with cross-functional teams to define and deliver new features
- Optimize performance, reliability, and security of applications

Skills Required:
- Python / Java / C++
- Data Structures & Algorithms
- System Design basics
- APIs and backend development
- SQL / NoSQL databases
- Git, Linux

Nice to Have:
- Experience with Docker / Kubernetes
- Exposure to Google Cloud Platform (GCP)
- Knowledge of machine learning frameworks"""

# Extract skills
resume_skills = extract_skills(resume_text)
job_skills = extract_skills(job_desc)

# Scores
similarity = calculate_similarity(resume_text, job_desc)
skill_result = skill_match(resume_skills, job_skills)

final = final_score(similarity, skill_result["match_percentage"])

print("\n===== RESULTS =====")
print("Similarity Score:", similarity, "%")
print("Skill Match:", skill_result["match_percentage"], "%")
print("Final Score:", final, "%")
print("Common Skills:", skill_result["common_skills"])
print("Missing Skills:", skill_result["missing_skills"])