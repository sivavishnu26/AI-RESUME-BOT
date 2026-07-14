def generate_feedback(resume_text, score, match_result=None):
    """
    Generate rule-based ATS feedback without any AI API.
    """

    feedback = []

    # Overall Score
    feedback.append(f"Resume Score: {score}/100\n")

    # Strengths
    strengths = []

    if score >= 80:
        strengths.append("Excellent ATS compatibility.")
    elif score >= 60:
        strengths.append("Good overall resume structure.")
    else:
        strengths.append("Resume has room for improvement.")

    if resume_text:
        strengths.append("Resume text was successfully extracted.")

    feedback.append("Strengths:")
    for item in strengths:
        feedback.append(f"- {item}")

    feedback.append("")

    # Weaknesses
    weaknesses = []

    if score < 80:
        weaknesses.append("Resume is missing some important technical skills.")

    if score < 60:
        weaknesses.append("Improve project descriptions and technical keywords.")

    feedback.append("Weaknesses:")
    if weaknesses:
        for item in weaknesses:
            feedback.append(f"- {item}")
    else:
        feedback.append("- No major weaknesses detected.")

    feedback.append("")

    # Missing Skills
    feedback.append("Missing Skills:")

    if match_result and match_result.get("missing_skills"):
        for skill in match_result["missing_skills"]:
            feedback.append(f"- {skill}")
    else:
        feedback.append("- No missing skills detected.")

    feedback.append("")

    # Suggestions
    suggestions = []

    if match_result and match_result.get("missing_skills"):
        suggestions.append(
            "Add the missing skills to your resume if you have experience with them."
        )

    suggestions.extend([
        "Include measurable achievements in your projects.",
        "Use action verbs such as Developed, Built, Designed, and Implemented.",
        "Add GitHub and LinkedIn profile links.",
        "Include certifications relevant to your target role.",
        "Tailor your resume to the specific job description."
    ])

    feedback.append("Suggestions:")
    for suggestion in suggestions:
        feedback.append(f"- {suggestion}")

    return "\n".join(feedback)