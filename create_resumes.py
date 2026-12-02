
from pathlib import Path

resumes = {
    "resume_john.txt": """Name: John
Role: Python Developer
Experience: 4 years
Skills: Python, Django, FastAPI, REST APIs
Database: PostgreSQL, MySQL
""",

    "resume_priya.txt": """Name: Priya
Role: Java Developer
Experience: 5 years
Skills: Java, Spring Boot, Hibernate, Microservices
Database: Oracle, MySQL
""",

    "resume_rahul.txt": """Name: Rahul
Role: Data Analyst
Experience: 3 years
Skills: Python, SQL, Power BI, Excel
Database: MySQL
""",

    "resume_sneha.txt": """Name: Sneha
Role: Full Stack Developer
Experience: 6 years
Skills: JavaScript, React, Node.js, Python
Database: MongoDB, PostgreSQL
"""
}

folder = Path("resumes")
folder.mkdir(exist_ok=True)

for filename, content in resumes.items():
    (folder / filename).write_text(content, encoding="utf-8")

print("Four dummy resumes created successfully!")
