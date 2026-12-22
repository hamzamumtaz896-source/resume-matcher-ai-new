import csv
import random
import os

random.seed(42)

os.makedirs("data/raw", exist_ok=True)

skills = [
    "Python", "SQL", "Machine Learning", "Excel",
    "CAD", "CNC", "Java", "Data Analysis"
]

with open("data/raw/candidates.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["candidate_id", "name", "skills"])

    for i in range(1, 301):
        writer.writerow([
            i,
            f"Candidate_{i}",
            ", ".join(random.sample(skills, 3))
        ])

with open("data/raw/jobs.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["job_id", "title", "required_skills"])

    for i in range(1, 61):
        writer.writerow([
            i,
            f"Job_{i}",
            ", ".join(random.sample(skills, 3))
        ])

with open("data/raw/applications.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["application_id", "candidate_id", "job_id"])

    for i in range(1, 1201):
        writer.writerow([
            i,
            random.randint(1, 300),
            random.randint(1, 60)
        ])

print("Data generation successful!")
