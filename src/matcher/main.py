def calculate_match(resume, job):
    resume_words = set(resume.lower().split())
    job_words = set(job.lower().split())

    if not job_words:
        return 0

    matched = resume_words.intersection(job_words)
    score = len(matched) / len(job_words) * 100
    return round(score, 2)


def main():
    resume = input("Enter your resume skills: ")
    job = input("Enter job requirements: ")

    score = calculate_match(resume, job)

    print(f"Resume Match Score: {score}%")


if __name__ == "__main__":
    main()
