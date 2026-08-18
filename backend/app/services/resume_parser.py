# backend/app/services/resume_parser.py

import re


# =========================================================
# CANONICAL SKILLS
# =========================================================

CANONICAL_SKILLS = {
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "TypeScript",
    "React",
    "Node.js",
    "Express",
    "Spring Boot",
    "Spring",
    "FastAPI",
    "Django",
    "Flask",
    "SQL",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "HTML",
    "CSS",
    "Tailwind",
    "Docker",
    "Kubernetes",
    "AWS",
    "Azure",
    "GCP",
    "Git",
    "GitHub",
    "REST API",
    "GraphQL",
    "Redis",
    "Kafka",
    "Microservices",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Natural Language Processing",
    "LLM",
    "OpenAI",
    "Embeddings",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Pandas",
    "NumPy",
    "Data Structures",
    "Algorithms",
    "OOP",
    "Operating Systems",
    "Computer Networks",
    "DBMS",
    "Testing",
    "Unit Testing",
    "Integration Testing",
    "CI/CD",
    "Code Review",
    "System Design",
    "Problem Solving",
}


# =========================================================
# ALIASES -> CANONICAL SKILL
# =========================================================

SKILL_ALIASES = {

    "python": "Python",

    "java": "Java",

    "c++": "C++",
    "cpp": "C++",
    "cplusplus": "C++",

    "javascript": "JavaScript",
    "js": "JavaScript",

    "typescript": "TypeScript",
    "ts": "TypeScript",

    "react": "React",
    "react.js": "React",
    "reactjs": "React",

    "node": "Node.js",
    "node.js": "Node.js",
    "nodejs": "Node.js",
    "node js": "Node.js",

    "express": "Express",
    "express.js": "Express",
    "expressjs": "Express",

    "spring boot": "Spring Boot",

    "spring": "Spring",

    "fastapi": "FastAPI",

    "django": "Django",

    "flask": "Flask",

    "sql": "SQL",
    "sql database": "SQL",
    "sql databases": "SQL",

    "mysql": "MySQL",

    "postgresql": "PostgreSQL",
    "postgres": "PostgreSQL",

    "mongodb": "MongoDB",
    "mongo db": "MongoDB",
    "mongo": "MongoDB",

    "html": "HTML",

    "css": "CSS",

    "tailwind": "Tailwind",
    "tailwind css": "Tailwind",

    "docker": "Docker",

    "kubernetes": "Kubernetes",
    "k8s": "Kubernetes",

    "aws": "AWS",
    "amazon web services": "AWS",

    "azure": "Azure",
    "microsoft azure": "Azure",

    "gcp": "GCP",
    "google cloud": "GCP",
    "google cloud platform": "GCP",

    "git": "Git",

    "github": "GitHub",

    "rest": "REST API",
    "rest api": "REST API",
    "rest apis": "REST API",
    "restful api": "REST API",
    "restful apis": "REST API",
    "restful services": "REST API",

    "graphql": "GraphQL",

    "redis": "Redis",

    "kafka": "Kafka",

    "microservices": "Microservices",
    "microservice": "Microservices",

    "machine learning": "Machine Learning",
    "ml": "Machine Learning",

    "deep learning": "Deep Learning",

    "nlp": "NLP",

    "natural language processing": (
        "Natural Language Processing"
    ),

    "llm": "LLM",
    "large language model": "LLM",
    "large language models": "LLM",

    "openai": "OpenAI",

    "embeddings": "Embeddings",

    "tensorflow": "TensorFlow",

    "pytorch": "PyTorch",

    "scikit-learn": "Scikit-learn",
    "scikit learn": "Scikit-learn",

    "pandas": "Pandas",

    "numpy": "NumPy",

    "data structures": "Data Structures",
    "data structure": "Data Structures",
    "ds": "Data Structures",

    "algorithms": "Algorithms",
    "algorithm": "Algorithms",

    "oop": "OOP",
    "object oriented programming": "OOP",
    "object-oriented programming": "OOP",
    "object oriented": "OOP",

    "operating systems": "Operating Systems",
    "operating system": "Operating Systems",
    "os": "Operating Systems",

    "computer networks": "Computer Networks",
    "computer network": "Computer Networks",
    "networking": "Computer Networks",

    "dbms": "DBMS",
    "database management system": "DBMS",
    "database management systems": "DBMS",

    "testing": "Testing",
    "software testing": "Testing",
    "automated testing": "Testing",

    "unit testing": "Unit Testing",
    "unit test": "Unit Testing",
    "unit tests": "Unit Testing",

    "integration testing": "Integration Testing",
    "integration test": "Integration Testing",
    "integration tests": "Integration Testing",

    "ci/cd": "CI/CD",
    "cicd": "CI/CD",
    "continuous integration": "CI/CD",
    "continuous deployment": "CI/CD",
    "continuous delivery": "CI/CD",

    "code review": "Code Review",
    "code reviews": "Code Review",

    "system design": "System Design",

    "problem solving": "Problem Solving",
    "problem-solving": "Problem Solving",
    "problem solving skills": "Problem Solving",
}


# =========================================================
# KEYWORDS
# =========================================================

KEYWORDS = {
    "software development",
    "software engineering",
    "scalable applications",
    "backend development",
    "backend services",
    "frontend development",
    "full stack",
    "full-stack",
    "rest api",
    "restful api",
    "api",
    "database",
    "relational database",
    "authentication",
    "authorization",
    "debugging",
    "testing",
    "unit testing",
    "integration testing",
    "code review",
    "version control",
    "deployment",
    "ci/cd",
    "problem solving",
    "problem-solving",
    "system design",
    "object oriented programming",
    "data structures",
    "algorithms",
    "cloud",
    "agile",
    "development lifecycle",
    "software lifecycle",
    "scalability",
    "performance optimization",
}


# =========================================================
# NORMALIZE TEXT
# =========================================================

def normalize(text: str) -> str:

    if not text:
        return ""

    text = text.lower()

    text = text.replace(
        "object-oriented",
        "object oriented"
    )

    text = text.replace(
        "full-stack",
        "full stack"
    )

    text = text.replace(
        "restful",
        "rest"
    )

    return re.sub(
        r"\s+",
        " ",
        text
    ).strip()


# =========================================================
# PHRASE MATCH
# =========================================================

def phrase_exists(
    phrase: str,
    text: str
) -> bool:

    phrase = normalize(
        phrase
    )

    text = normalize(
        text
    )

    if not phrase:
        return False

    return bool(
        re.search(
            r"(?<![a-z0-9])"
            + re.escape(phrase)
            + r"(?![a-z0-9])",
            text
        )
    )


# =========================================================
# EXTRACT CANONICAL SKILLS
# =========================================================

def extract_skills(
    text: str
) -> set[str]:

    normalized_text = normalize(
        text
    )

    found = set()

    for alias, canonical in SKILL_ALIASES.items():

        if phrase_exists(
            alias,
            normalized_text
        ):

            found.add(
                canonical
            )

    return found


# =========================================================
# EXTRACT KEYWORDS
# =========================================================

def extract_keywords(
    text: str
) -> set[str]:

    normalized_text = normalize(
        text
    )

    found = set()

    for keyword in KEYWORDS:

        if phrase_exists(
            keyword,
            normalized_text
        ):

            found.add(
                keyword
            )

    return found


# =========================================================
# REQUIREMENT -> RESUME MATCHING
# =========================================================

def requirement_matches_resume(
    requirement: str,
    resume_text: str
) -> bool:

    requirement = normalize(
        requirement
    )

    resume_text = normalize(
        resume_text
    )

    if not requirement:
        return False

    # -----------------------------------------------------
    # Direct match
    # -----------------------------------------------------

    if phrase_exists(
        requirement,
        resume_text
    ):
        return True


    # -----------------------------------------------------
    # Alias match
    # -----------------------------------------------------

    if requirement in SKILL_ALIASES:

        canonical = SKILL_ALIASES[
            requirement
        ]

        for alias, mapped_skill in SKILL_ALIASES.items():

            if mapped_skill != canonical:
                continue

            if phrase_exists(
                alias,
                resume_text
            ):
                return True


    # -----------------------------------------------------
    # Requirement groups
    # -----------------------------------------------------

    requirement_groups = {

        "relational database": {
            "sql",
            "mysql",
            "postgresql",
            "postgres",
        },

        "relational databases": {
            "sql",
            "mysql",
            "postgresql",
            "postgres",
        },

        "database experience": {
            "sql",
            "mysql",
            "postgresql",
            "mongodb",
            "dbms",
        },

        "database management": {
            "dbms",
            "sql",
            "mysql",
            "postgresql",
        },

        "object oriented programming": {
            "oop",
            "object oriented programming",
            "object-oriented programming",
        },

        "object-oriented programming": {
            "oop",
            "object oriented programming",
        },

        "data structures and algorithms": {
            "data structures",
            "algorithms",
        },

        "data structures & algorithms": {
            "data structures",
            "algorithms",
        },

        "cloud platform": {
            "aws",
            "azure",
            "gcp",
        },

        "cloud platforms": {
            "aws",
            "azure",
            "gcp",
        },

        "version control": {
            "git",
            "github",
        },

        "restful services": {
            "rest",
            "rest api",
            "rest apis",
        },

        "restful apis": {
            "rest",
            "rest api",
            "rest apis",
        },
    }


    if requirement in requirement_groups:

        for alias in requirement_groups[
            requirement
        ]:

            if phrase_exists(
                alias,
                resume_text
            ):

                return True


    return False


# =========================================================
# CANONICAL SKILL WEIGHTS
# =========================================================

REQUIRED_SKILL_WEIGHTS = {

    "Data Structures": 4.0,
    "Algorithms": 4.0,
    "OOP": 4.0,

    "Java": 3.5,
    "C++": 3.5,
    "Python": 3.5,
    "JavaScript": 3.5,

    "SQL": 4.0,
    "MySQL": 4.0,
    "PostgreSQL": 4.0,
    "DBMS": 3.5,

    "Operating Systems": 3.0,
    "Computer Networks": 3.0,

    "REST API": 3.0,

    "Git": 2.0,
    "GitHub": 1.5,
}


PREFERRED_SKILL_WEIGHTS = {

    "React": 1.5,
    "Node.js": 2.0,
    "Express": 2.0,
    "MongoDB": 1.5,

    "Docker": 1.5,
    "Kubernetes": 1.5,

    "AWS": 2.0,
    "Azure": 2.0,
    "GCP": 2.0,

    "TypeScript": 1.5,

    "GraphQL": 1.5,
    "Redis": 1.5,
    "Kafka": 1.5,

    "Microservices": 2.0,

    "Testing": 2.0,
    "Unit Testing": 2.0,
    "Integration Testing": 2.0,

    "CI/CD": 2.0,
    "Code Review": 1.5,

    "System Design": 2.0,
}


# =========================================================
# FALLBACK REQUIREMENT SCORE
# =========================================================

def calculate_requirement_score(
    resume_skills: set[str],
    job_skills: set[str]
) -> tuple[float, dict]:

    if not job_skills:

        return 0.0, {
            "required": [],
            "preferred": []
        }

    required_results = []

    preferred_results = []

    required_total = 0.0
    required_matched = 0.0

    preferred_total = 0.0
    preferred_matched = 0.0


    for skill in job_skills:

        if skill in REQUIRED_SKILL_WEIGHTS:

            weight = REQUIRED_SKILL_WEIGHTS[
                skill
            ]

            required_total += weight

            matched = (
                skill in resume_skills
            )

            if matched:
                required_matched += weight

            required_results.append({

                "skill": skill,

                "matched": matched,

                "weight": weight
            })

        else:

            weight = PREFERRED_SKILL_WEIGHTS.get(
                skill,
                1.0
            )

            preferred_total += weight

            matched = (
                skill in resume_skills
            )

            if matched:
                preferred_matched += weight

            preferred_results.append({

                "skill": skill,

                "matched": matched,

                "weight": weight
            })


    total_weight = (
        required_total
        +
        preferred_total
    )

    matched_weight = (
        required_matched
        +
        preferred_matched
    )


    if total_weight == 0:

        score = 0.0

    else:

        score = (
            matched_weight
            /
            total_weight
        )


    return score, {

        "required":
            required_results,

        "preferred":
            preferred_results
    }