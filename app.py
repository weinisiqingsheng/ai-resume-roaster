import streamlit as st
import re

st.set_page_config(
    page_title="AI Resume Roaster",
    page_icon="🔥",
    layout="centered"
)

WEAK_PHRASES = [
    "responsible for",
    "worked on",
    "helped with",
    "assisted with",
    "familiar with",
    "participated in",
    "various tasks",
    "hard working",
    "team player"
]

STRONG_VERBS = [
    "analyzed",
    "built",
    "created",
    "improved",
    "automated",
    "visualized",
    "managed",
    "designed",
    "optimized",
    "developed"
]


def count_numbers(text):
    return len(re.findall(r"\d+", text))


def find_weak_phrases(text):
    text_lower = text.lower()
    found = []

    for phrase in WEAK_PHRASES:
        if phrase in text_lower:
            found.append(phrase)

    return found


def count_strong_verbs(text):
    text_lower = text.lower()
    count = 0

    for verb in STRONG_VERBS:
        count += text_lower.count(verb)

    return count


def calculate_resume_score(text):
    score = 100

    weak_phrases = find_weak_phrases(text)
    number_count = count_numbers(text)
    strong_verb_count = count_strong_verbs(text)

    score -= len(weak_phrases) * 8

    if number_count < 3:
        score -= 20

    if strong_verb_count < 5:
        score -= 15

    if len(text.split()) < 150:
        score -= 10

    return max(score, 0)


def generate_roast(text):
    weak_phrases = find_weak_phrases(text)
    number_count = count_numbers(text)
    strong_verb_count = count_strong_verbs(text)

    roasts = []

    if weak_phrases:
        roasts.append(
            "You are using weak phrases like "
            + ", ".join(weak_phrases)
            + ". That sounds more like a job description than an achievement."
        )

    if number_count < 3:
        roasts.append(
            "Your resume barely uses numbers. Recruiters love numbers because they make your impact easier to understand."
        )

    if strong_verb_count < 5:
        roasts.append(
            "Your action verbs are not strong enough. Try using words like analyzed, built, improved, automated, or optimized."
        )

    if len(text.split()) < 150:
        roasts.append(
            "Your resume text looks too short. Either you pasted only part of it, or your resume needs more detail."
        )

    if not roasts:
        roasts.append(
            "Honestly, this is not bad. Your resume has some measurable details and decent action verbs. Still, it could probably be sharper."
        )

    return roasts


def rewrite_example_bullet(bullet):
    bullet_lower = bullet.lower()

    if "responsible for" in bullet_lower:
        return bullet.replace("Responsible for", "Analyzed").replace("responsible for", "analyzed")

    if "worked on" in bullet_lower:
        return bullet.replace("Worked on", "Built and improved").replace("worked on", "built and improved")

    if "helped with" in bullet_lower:
        return bullet.replace("Helped with", "Supported and improved").replace("helped with", "supported and improved")

    return "Try rewriting this bullet with a stronger action verb, a specific task, and a measurable result."


st.title("🔥 AI Resume Roaster")
st.write("Paste your resume text below and get roasted into a better candidate.")

resume_text = st.text_area(
    "Paste your resume text here:",
    height=300,
    placeholder="Example: Responsible for analyzing sales data..."
)

if st.button("Roast My Resume"):
    if not resume_text.strip():
        st.warning("Paste your resume first. I cannot roast invisible experience.")
    else:
        score = calculate_resume_score(resume_text)
        roasts = generate_roast(resume_text)

        st.subheader(f"Resume Roast Score: {score}/100")

        if score >= 80:
            st.success("Not bad. Your resume has potential.")
        elif score >= 60:
            st.warning("Decent, but still sounds a little generic.")
        else:
            st.error("This resume needs serious work.")

        st.subheader("Roast Feedback")
        for roast in roasts:
            st.write("- " + roast)

        st.subheader("Bullet Rewrite Example")

        lines = resume_text.split("\n")
        bullets = [line.strip("-• ") for line in lines if len(line.strip()) > 20]

        if bullets:
            original = bullets[0]
            improved = rewrite_example_bullet(original)

            st.write("**Before:**")
            st.write(original)

            st.write("**After:**")
            st.write(improved)
        else:
            st.write("Add resume bullet points so I can rewrite one.")
