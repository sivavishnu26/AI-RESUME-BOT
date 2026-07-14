from app.data.skills import SKILLS

def extract_skills(text: str):
    found_skills = []
    resume = text.lower()

    for skill in SKILLS:
        if skill.lower() in resume:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))