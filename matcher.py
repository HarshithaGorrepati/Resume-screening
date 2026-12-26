import re
import pandas as pd
import pdfplumber
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ["python", "java", "sql", "html", "css", "javascript", "react", "spring", "git",
          "excel", "power bi", "tableau", "statistics", "pandas", "numpy", "scikit-learn",
          "machine learning", "deep learning", "tensorflow", "pytorch", "nlp", "rest api",
          "flask", "streamlit"]
DEGREES = {"B.Tech/B.E": r"\bb\.?\s?tech\b|\bb\.e\b|bachelor of (technology|engineering)",
           "B.Sc": r"\bb\.?sc\b", "BCA": r"\bbca\b",
           "M.Tech": r"\bm\.?\s?tech\b", "MCA": r"\bmca\b", "MBA": r"\bmba\b"}

def extract_text(file):
    with pdfplumber.open(file) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)

def preprocess(text):
    """Lowercase, tokenise, remove stop words, trim simple plurals."""
    tokens = re.findall(r"[a-z][a-z+#-]*", text.lower())
    tokens = [t[:-1] if len(t) > 3 and t.endswith("s") and not t.endswith("ss") else t
              for t in tokens if t not in ENGLISH_STOP_WORDS]
    return " ".join(tokens)

def find_skills(text):
    low = re.sub(r"\s+", " ", text.lower())
    return {s for s in SKILLS if re.search(rf"(?<![a-z]){re.escape(s)}(?![a-z])", low)}

def find_qualifications(text):
    return [d for d, pattern in DEGREES.items() if re.search(pattern, text.lower())]

def find_experience(text):
    """Largest 'N years' mentioned; 0 if none."""
    found = re.findall(r"(\d+(?:\.\d+)?)\+?\s*years?(?:\s+of)?\s+experience", text.lower())
    return max(map(float, found), default=0.0)

def recommend(resume_text, jobs):
    skills, years = find_skills(resume_text), find_experience(resume_text)
    docs = [preprocess(resume_text)] + [
        preprocess(f"{j.title} {j.description} {j.skills.replace(';', ' ')}")
        for j in jobs.itertuples()]
    matrix = TfidfVectorizer(ngram_range=(1, 2)).fit_transform(docs)
    similarity = cosine_similarity(matrix[0], matrix[1:])[0]
    rows = []
    for job, sim in zip(jobs.itertuples(), similarity):
        need = set(job.skills.split(";"))
        coverage = len(need & skills) / len(need)
        exp = 1.0 if job.min_experience == 0 else min(years / job.min_experience, 1.0)
        score = 100 * (0.6 * coverage + 0.3 * sim + 0.1 * exp)
        rows.append({"Job": job.title, "Score": round(score, 1),
                     "TF-IDF similarity": round(float(sim), 3),
                     "Matched skills": ", ".join(sorted(need & skills)),
                     "Missing skills": ", ".join(sorted(need - skills))})
    return pd.DataFrame(rows).sort_values("Score", ascending=False, ignore_index=True)
