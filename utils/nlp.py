import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Skill Database (use set for fast lookup)
SKILL_DB = set([
    # Programming
    "python", "java", "c++", "c", "javascript", "typescript", "go",

    # Web
    "html", "css", "react", "node", "express", "flask", "django",
    "rest api", "graphql",

    # Database
    "sql", "mysql", "postgresql", "mongodb", "nosql", "redis",

    # ML / Data
    "machine learning", "deep learning", "data analysis",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",

    # DevOps / Tools
    "git", "github", "docker", "kubernetes", "linux",

    # CS Core
    "data structures", "algorithms", "system design",
    "operating systems", "networking",

    # Cloud
    "aws", "gcp", "google cloud", "azure"
])

# Synonyms mapping
SKILL_SYNONYMS = {
    "ml": "machine learning",
    "dl": "deep learning",
    "rest apis": "rest api",
    "api": "rest api",
    "react.js": "react",
    "node.js": "node",
    "js": "javascript",
    "firestore": "nosql",
    "gcp": "google cloud"
}


def normalize_text(text):
    text = text.lower()

    for key, value in SKILL_SYNONYMS.items():
        text = text.replace(key, value)

    return text


def extract_keywords(text):
    doc = nlp(text)
    keywords = set()

    for token in doc:
        if token.is_alpha and not token.is_stop:
            keywords.add(token.lemma_.lower())

    return list(keywords)


def extract_skills(text):
    text = normalize_text(text)

    found_skills = set()

    # Direct match
    for skill in SKILL_DB:
        if skill in text:
            found_skills.add(skill)

    return list(found_skills)