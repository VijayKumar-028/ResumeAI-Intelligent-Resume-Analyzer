
import re

SKILL_DATABASE = {
    "Programming": {
        "Python": ["python"],
        "Java": ["java"],
        "C++": ["c++"],
        "JavaScript": ["javascript", "js"],
        "C": ["c programming"],
    },

    "Frontend": {
        "React": ["react", "react.js"],
        "Angular": ["angular"],
        "HTML": ["html"],
        "CSS": ["css"],
        "Tailwind CSS": ["tailwind css", "tailwind"],
    },

    "Backend": {
        "FastAPI": ["fastapi"],
        "Django": ["django"],
        "Flask": ["flask"],
        "Node.js": ["node.js", "nodejs"],
        "Spring Boot": ["spring boot"],
    },

    "Databases": {
        "SQL": ["sql"],
        "MySQL": ["mysql"],
        "PostgreSQL": ["postgresql", "postgres"],
        "MongoDB": ["mongodb"],
        "Redis": ["redis"],
    },

    "AI/ML": {
        "Machine Learning": ["machine learning"],
        "Deep Learning": ["deep learning"],
        "NLP": ["natural language processing", "nlp"],
        "TensorFlow": ["tensorflow"],
        "PyTorch": ["pytorch"],
        "Scikit-learn": ["scikit-learn", "sklearn"],
    },

    "Data Analytics": {
        "Excel": ["excel", "microsoft excel"],
        "Power BI": ["power bi"],
        "Tableau": ["tableau"],
        "Pandas": ["pandas"],
        "NumPy": ["numpy"],
    },

    "Cloud & DevOps": {
        "AWS": ["aws", "amazon web services"],
        "Azure": ["azure", "microsoft azure"],
        "Docker": ["docker"],
        "Kubernetes": ["kubernetes"],
        "Jenkins": ["jenkins"],
        "Git": ["git"],
    },
}


def extract_skills(text: str) -> list[dict]:
    """
    Extract recognized technical skills and their evidence.

    Works with both resume text and job description text.
    """

    extracted_skills = []

    # Split text into individual lines/sentences for evidence
    sentences = re.split(r"[\n.!?;]+", text)

    for category, skills in SKILL_DATABASE.items():

        for skill, aliases in skills.items():

            evidence = []

            for sentence in sentences:

                for alias in aliases:

                    pattern = (
                        r"(?<!\w)"
                        + re.escape(alias)
                        + r"(?!\w)"
                    )

                    if re.search(pattern, sentence, re.IGNORECASE):
                        evidence.append(sentence.strip())
                        break

            if evidence:
                extracted_skills.append({
                    "skill": skill,
                    "category": category,
                    "evidence": evidence
                })

    return extracted_skills
