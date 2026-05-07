# AI Resume Screening System

resume = input("Enter resume skills: ").lower()

# Job role matching
if "python" in resume and "sql" in resume:
    print("Recommended Role: Data Analyst")

elif "machine learning" in resume or "tensorflow" in resume:
    print("Recommended Role: Machine Learning Engineer")

elif "html" in resume and "css" in resume:
    print("Recommended Role: Web Developer")

elif "marketing" in resume or "seo" in resume:
    print("Recommended Role: Digital Marketing Analyst")

else:
    print("Recommended Role: General Intern")