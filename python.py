
# CareerPulse - Career Readiness Analyzer

roles = {
    "Python Developer": {
        "Python", "SQL", "Git", "OOP", "Problem Solving"
    },
    "Web Developer": {
        "HTML", "CSS", "JavaScript", "Python", "Git"
    },
    "Data Analyst": {
        "Python", "SQL", "Excel", "Statistics", "Power BI"
    }
}

print("\n===== CAREERPULSE =====")

name = input("Enter your name: ")
role = input("Target IT role: ").title()

if role not in roles:
    print("Role not available!")
else:
    skills = set(
        skill.strip().title()
        for skill in input("Enter your skills (comma separated): ").split(",")
    )

    required = roles[role]
    matched = skills & required
    missing = required - skills

    score = len(matched) / len(required) * 100

    print("\n===== CAREER REPORT =====")
    print("Candidate:", name)
    print("Target Role:", role)
    print(f"Readiness Score: {score:.0f}%")

    print("\nMatched Skills:", ", ".join(sorted(matched)) or "None")
    print("Skills to Improve:", ", ".join(sorted(missing)) or "None")

    if score >= 80:
        print("\nStatus: Excellent preparation!")
    elif score >= 50:
        print("\nStatus: Good progress. Keep learning!")
    else:
        print("\nStatus: More skill development needed.")
