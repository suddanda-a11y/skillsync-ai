import os
import json
import pandas as pd
import streamlit as st
import plotly.express as px

from modules.resume_parser import extract_text_from_pdf
from modules.skill_extractor import extract_skills, extract_job_skills
from modules.matching_engine import calculate_match_score
from modules.recommendation import (
    find_missing_skills,
    generate_recommendations
)
from modules.skill_priority import analyze_skill_priority
from modules.learning_roadmap import generate_learning_roadmap
from modules.progress_tracker import (
    load_progress,
    save_progress,
    calculate_progress
)
from modules.resume_improver import (
    detect_resume_sections,
    analyze_achievements,
    get_action_verb_suggestions,
    generate_improvement_checklist,
    detect_weak_phrases,
    analyze_ats_friendliness,
    calculate_resume_improvement_score
)
from modules.semantic_matcher import calculate_semantic_match_score
from modules.skill_gap_analyzer import analyze_skill_gaps
from modules.personalized_recommender import (
    generate_personalized_recommendations
)
from modules.resume_bullet_generator import (
    improve_resume_bullet as improve_resume_bullet_rule_based
)
from modules.ai_resume_improver import (
    improve_resume_bullet as improve_resume_bullet_ai
)
from modules.ai_resume_reviewer import review_full_resume
from modules.pdf_report_generator import generate_career_report
from modules.history_manager import (
    initialize_database,
    save_analysis,
    get_analysis_history,
    delete_analysis,
    clear_analysis_history
)


# =========================================================
# APPLICATION CONFIGURATION
# VERSION 10.1
# =========================================================

st.set_page_config(
    page_title="SkillSync AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

os.makedirs("output", exist_ok=True)
os.makedirs("assets", exist_ok=True)

initialize_database()


# =========================================================
# ORIGINAL INTERNAL CSS
# =========================================================

st.markdown("""
<style>
.main {
    background-color: #f8f9fc;
}

.block-container {
    padding-top: 2rem;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #4f46e5;
    text-align: center;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #64748b;
    margin-bottom: 30px;
}

.section-title {
    color: #4f46e5;
    font-size: 25px;
    font-weight: 700;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    text-align: center;
}

.metric-value {
    font-size: 30px;
    font-weight: bold;
    color: #4f46e5;
}

.metric-label {
    color: #64748b;
    font-size: 14px;
}

div.stButton > button {
    border-radius: 8px;
    font-weight: 600;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# VERSION 10.1 - EXTERNAL PROFESSIONAL CSS THEME
# =========================================================

def load_custom_css():

    css_path = os.path.join(
        "assets",
        "style.css"
    )

    try:

        with open(
            css_path,
            "r",
            encoding="utf-8"
        ) as css_file:

            css = css_file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )

    except FileNotFoundError:

        st.warning(
            "Custom theme not found. "
            "Please check that assets/style.css exists."
        )


# Load the external stylesheet after the original CSS
load_custom_css()


# =========================================================
# SESSION STATE
# =========================================================

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "job_description" not in st.session_state:
    st.session_state.job_description = ""

if "target_role" not in st.session_state:
    st.session_state.target_role = ""

if "experience_level" not in st.session_state:
    st.session_state.experience_level = "Fresher"

if "bullet_result" not in st.session_state:
    st.session_state.bullet_result = None

if "ai_bullet_result" not in st.session_state:
    st.session_state.ai_bullet_result = None

if "ai_resume_review_result" not in st.session_state:
    st.session_state.ai_resume_review_result = None

if "confirm_clear_history" not in st.session_state:
    st.session_state.confirm_clear_history = False


# =========================================================
# HEADER
# =========================================================

def show_header():

    st.markdown(
        '<div class="main-title">🎯 SkillSync AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'AI-Powered Resume Intelligence & Personalized Career Gap Analyzer'
        '</div>',
        unsafe_allow_html=True
    )


# =========================================================
# METRIC CARD
# =========================================================

def show_metric(label, value):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# SIDEBAR NAVIGATION - VERSION 10.1
# =========================================================

def show_sidebar():

    st.sidebar.title("🎯 SkillSync AI")

    st.sidebar.markdown("---")

    page = st.sidebar.radio(
        "Navigation",
        [
            "Dashboard",
            "Resume Analysis",
            "Skill Gap Analysis",
            "Learning Roadmap",
            "Progress Tracker",
            "Resume Improvement",
            "Career Analysis History",
            "Career Analytics Dashboard"
        ]
    )

    st.sidebar.markdown("---")

    st.sidebar.info(
        "SkillSync AI helps you understand your resume, "
        "identify skill gaps and improve your career readiness."
    )

    st.sidebar.caption("Version 10.1")

    return page
# =========================================================
# RESUME ANALYSIS ENGINE
# =========================================================

def analyze_resume(
    resume_text,
    job_description,
    target_role,
    experience_level
):

    detected_skills = extract_skills(resume_text)

    required_skills = extract_job_skills(job_description)

    missing_skills = find_missing_skills(
        detected_skills,
        required_skills
    )

    tfidf_score = calculate_match_score(
        resume_text,
        job_description
    )

    semantic_score = calculate_semantic_match_score(
        resume_text,
        job_description
    )

    skill_gap_results = analyze_skill_gaps(
        detected_skills,
        required_skills
    )

    recommendations = generate_recommendations(
        missing_skills
    )

    personalized_recommendations = (
        generate_personalized_recommendations(
            missing_skills,
            target_role,
            experience_level
        )
    )

    skill_priorities = analyze_skill_priority(
        missing_skills
    )

    roadmap = generate_learning_roadmap(
        missing_skills
    )

    results = {
        "detected_skills": detected_skills,
        "required_skills": required_skills,
        "missing_skills": missing_skills,
        "tfidf_score": tfidf_score,
        "semantic_score": semantic_score,
        "skill_gap_results": skill_gap_results,
        "recommendations": recommendations,
        "personalized_recommendations": personalized_recommendations,
        "skill_priorities": skill_priorities,
        "roadmap": roadmap,
        "target_role": target_role,
        "experience_level": experience_level
    }

    save_analysis(results)

    return results


# =========================================================
# DASHBOARD PAGE - VERSION 10.1
# =========================================================

def dashboard_page():

    show_header()

    st.markdown("## 🏠 Welcome to Your Career Dashboard")

    st.write(
        "Analyze your resume, discover missing skills, "
        "build a learning roadmap and improve your career readiness."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric("Project Version", "10.1")

    with col2:
        show_metric("Core Features", "9+")

    with col3:
        show_metric("Analysis Engine", "AI + NLP")

    st.markdown("---")

    st.subheader("🚀 Application Features")

    features = [
        (
            "📄 Resume Analysis",
            "Upload your resume and compare it with a job description."
        ),
        (
            "🧠 Skill Gap Analysis",
            "Identify matched skills and missing technical skills."
        ),
        (
            "🎯 Personalized Recommendations",
            "Get recommendations based on your target role."
        ),
        (
            "📚 Learning Roadmap",
            "Generate a structured plan to learn missing skills."
        ),
        (
            "📈 Progress Tracker",
            "Track your learning progress."
        ),
        (
            "✨ Resume Improvement",
            "Check resume sections, weak phrases, achievements and ATS-related basics."
        ),
        (
            "🤖 AI Resume Review",
            "Get AI-powered feedback on your complete resume."
        ),
        (
            "📑 PDF Career Report",
            "Generate a downloadable career analysis report."
        ),
        (
            "🗂️ Career History",
            "View your previous resume analyses."
        ),
        (
            "📊 Career Analytics",
            "Explore your career analysis statistics."
        )
    ]

    for title, description in features:

        with st.expander(title):
            st.write(description)

    st.info(
        "Start by opening Resume Analysis from the sidebar."
    )


# =========================================================
# RESUME ANALYSIS PAGE
# =========================================================

def resume_analysis_page():

    show_header()

    st.markdown(
        '<div class="section-title">📄 Resume Analysis</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Upload your resume and enter a job description "
        "to analyze your career compatibility."
    )

    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=200,
        placeholder="Paste the complete job description here..."
    )

    col1, col2 = st.columns(2)

    with col1:
        target_role = st.text_input(
            "Target Job Role",
            placeholder="Example: Python Developer"
        )

    with col2:
        experience_level = st.selectbox(
            "Experience Level",
            [
                "Fresher",
                "Beginner",
                "Intermediate",
                "Experienced"
            ]
        )

    if st.button(
        "🚀 Analyze My Resume",
        type="primary",
        width="stretch"
    ):

        if uploaded_file is None:
            st.error("Please upload your resume PDF.")

        elif not job_description.strip():
            st.error("Please enter a job description.")

        elif not target_role.strip():
            st.error("Please enter your target job role.")

        else:

            try:

                with st.spinner("Analyzing your resume..."):

                    resume_text = extract_text_from_pdf(
                        uploaded_file
                    )

                    if not resume_text.strip():

                        st.error(
                            "No readable text found in this PDF. "
                            "Please upload a text-based PDF."
                        )

                        return

                    results = analyze_resume(
                        resume_text,
                        job_description,
                        target_role,
                        experience_level
                    )

                    st.session_state.resume_text = resume_text
                    st.session_state.job_description = job_description
                    st.session_state.target_role = target_role
                    st.session_state.experience_level = experience_level
                    st.session_state.analysis_results = results

                st.success(
                    "Resume analysis completed successfully!"
                )

            except Exception as error:

                st.error(
                    f"An error occurred during analysis: {error}"
                )

    results = st.session_state.analysis_results

    if results is None:
        return

    st.markdown("---")

    st.subheader("📊 Resume Analysis Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric(
            "TF-IDF Match",
            f"{results['tfidf_score']:.2f}%"
        )

    with col2:
        show_metric(
            "Semantic Match",
            f"{results['semantic_score']:.2f}%"
        )

    with col3:
        show_metric(
            "Skill Coverage",
            f"{results['skill_gap_results']['coverage_percentage']:.2f}%"
        )

    st.markdown("### 📌 Match Score Explanation")

    st.write(
        "The TF-IDF score measures text similarity. "
        "The semantic score estimates contextual similarity. "
        "Neither score represents a hiring probability."
    )

    st.progress(
        max(
            0.0,
            min(1.0, float(results["tfidf_score"]) / 100)
        )
    )

    if results["tfidf_score"] >= 70:

        st.success(
            "Your resume has a relatively strong text match."
        )

    elif results["tfidf_score"] >= 40:

        st.warning(
            "Your resume has a moderate text match."
        )

    else:

        st.info(
            "Your resume may need more relevant job-related content."
        )

    st.markdown("---")

    st.subheader("🛠️ Skills Detected")

    if results["detected_skills"]:
        st.write(", ".join(results["detected_skills"]))
    else:
        st.warning("No recognized skills were detected.")

    st.subheader("🎯 Skills Required by the Job")

    if results["required_skills"]:
        st.write(", ".join(results["required_skills"]))
    else:
        st.warning(
            "No recognized skills were detected in the job description."
        )

    st.subheader("❌ Missing Skills")

    if results["missing_skills"]:

        for skill in results["missing_skills"]:
            st.write(f"🔸 {skill}")

    else:

        st.success(
            "No missing skills detected by the skill extractor!"
        )

    st.markdown("---")

    st.subheader("💡 Basic Recommendations")

    for recommendation in results["recommendations"]:
        st.write(f"👉 {recommendation}")

    st.markdown("---")

    st.subheader("🎯 Personalized Career Recommendations")

    for item in results["personalized_recommendations"]:

        with st.expander(
            f"📌 {item.get('skill', 'Skill')}"
        ):

            st.write(
                "**Career Relevance:**",
                item.get(
                    "career_relevance",
                    "Not available"
                )
            )

            st.write(
                "**Learning Level:**",
                item.get(
                    "learning_level",
                    "Not available"
                )
            )

            st.write(
                "**Learning Task:**",
                item.get(
                    "learning_task",
                    "Not available"
                )
            )

            st.write(
                "**Suggested Project:**",
                item.get(
                    "project",
                    item.get("mini_project", "Not available")
                )
            )

            st.write(
                "**Learning Resource:**",
                item.get(
                    "resource",
                    item.get("resource_url", "Not available")
                )
            )

    st.markdown("---")

    st.subheader("📑 Download Career Report")

    if st.button("Generate PDF Career Report"):

        try:

            report_path = os.path.join(
                "output",
                "SkillSync_Career_Report.pdf"
            )

            generate_career_report(
                results,
                report_path
            )

            with open(report_path, "rb") as file:

                st.download_button(
                    "⬇️ Download Your Career Report",
                    data=file,
                    file_name="SkillSync_Career_Report.pdf",
                    mime="application/pdf"
                )

        except Exception as error:

            st.error(
                f"PDF generation failed: {error}"
            )


# =========================================================
# SKILL GAP ANALYSIS PAGE
# =========================================================

def skill_gap_page():

    show_header()

    st.markdown(
        '<div class="section-title">🧠 Skill Gap Analysis</div>',
        unsafe_allow_html=True
    )

    results = st.session_state.analysis_results

    if results is None:

        st.warning(
            "Please complete Resume Analysis first."
        )

        return

    gap = results["skill_gap_results"]

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric(
            "Total Skills",
            gap["total_skills"]
        )

    with col2:
        show_metric(
            "Matched Skills",
            gap["matched_count"]
        )

    with col3:
        show_metric(
            "Missing Skills",
            gap["missing_count"]
        )

    st.markdown("---")

    st.subheader("📊 Skill Coverage")

    st.progress(
        max(
            0.0,
            min(
                1.0,
                float(gap["coverage_percentage"]) / 100
            )
        )
    )

    st.write(
        f"Coverage: {gap['coverage_percentage']:.2f}%"
    )

    st.write(
        f"Skill Gap: {gap['gap_percentage']:.2f}%"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("✅ Matched Skills")

        for skill in gap["matched_skills"]:
            st.success(skill)

    with col2:

        st.subheader("❌ Missing Skills")

        for skill in gap["missing_skills"]:
            st.error(skill)

    st.markdown("---")

    st.subheader("📂 Skill Category Analysis")

    category_results = gap.get(
        "category_results",
        {}
    )

    if isinstance(category_results, dict):

        for category, details in category_results.items():

            with st.expander(str(category)):

                if isinstance(details, dict):

                    for key, value in details.items():
                        st.write(f"**{key}:** {value}")

                else:

                    st.write(details)

    else:

        st.write(category_results)

    st.subheader("⭐ Skill Priority")

    for item in results["skill_priorities"]:

        with st.expander(
            item.get("skill", "Skill")
        ):

            st.write(
                "**Priority:**",
                item.get("priority", "Not available")
            )

            st.write(
                "**Reason:**",
                item.get("reason", "Not available")
            )


# =========================================================
# LEARNING ROADMAP PAGE
# =========================================================

def learning_roadmap_page():

    show_header()

    st.markdown(
        '<div class="section-title">📚 Personalized Learning Roadmap</div>',
        unsafe_allow_html=True
    )

    results = st.session_state.analysis_results

    if results is None:

        st.warning(
            "Please complete Resume Analysis first."
        )

        return

    roadmap = results["roadmap"]

    if not roadmap:

        st.success(
            "No missing skills were identified. "
            "You can continue improving your existing skills."
        )

        return

    st.write(
        "Follow the learning tasks below to improve your skills."
    )

    for index, item in enumerate(roadmap):

        week = item.get("week", index + 1)
        skill = item.get("skill", "Skill")
        task = item.get("task", "Practice this skill.")
        hours = item.get("estimated_hours", 0)

        with st.expander(
            f"📅 Week {week} – {skill}",
            expanded=(index == 0)
        ):

            st.write(f"**Skill:** {skill}")
            st.write(f"**Task:** {task}")
            st.write(f"**Estimated Hours:** {hours}")

    st.info(
        "Use the Progress Tracker page to mark completed learning tasks."
    )


# =========================================================
# PROGRESS TRACKER PAGE
# =========================================================

def progress_tracker_page():

    show_header()

    st.markdown(
        '<div class="section-title">📈 Learning Progress Tracker</div>',
        unsafe_allow_html=True
    )

    results = st.session_state.analysis_results

    if results is None:

        st.warning(
            "Please complete Resume Analysis first."
        )

        return

    roadmap = results["roadmap"]

    progress = load_progress()

    if not isinstance(progress, dict):
        progress = {}

    st.write(
        "Mark the tasks you have completed."
    )

    updated_progress = progress.copy()

    for index, item in enumerate(roadmap):

        week = item.get("week", index + 1)
        skill = item.get("skill", "Skill")
        task = item.get("task", "Learning task")

        key = f"week_{week}_{skill}"

        completed = st.checkbox(
            f"Week {week}: {skill} – {task}",
            value=bool(progress.get(key, False)),
            key=f"progress_checkbox_{index}_{key}"
        )

        updated_progress[key] = completed

    if st.button(
        "💾 Save Learning Progress",
        type="primary"
    ):

        try:

            save_progress(updated_progress)

            st.success(
                "Your learning progress has been saved!"
            )

        except Exception as error:

            st.error(
                f"Could not save progress: {error}"
            )

    st.markdown("---")

    try:

        percentage = calculate_progress(
            updated_progress
        )

        if isinstance(percentage, (int, float)):

            if percentage <= 1:
                percentage *= 100

            percentage = max(
                0,
                min(100, percentage)
            )

            st.subheader("📊 Overall Progress")

            st.progress(percentage / 100)

            st.metric(
                "Completion",
                f"{percentage:.2f}%"
            )

    except Exception as error:

        st.info(
            f"Progress summary is temporarily unavailable: {error}"
        )
        # =========================================================
# RESUME IMPROVEMENT PAGE - VERSION 10.1
# =========================================================

def resume_improvement_page():

    show_header()

    st.markdown(
        '<div class="section-title">✨ AI-Powered Resume Improvement</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Analyze your resume structure, writing quality, "
        "achievements and basic ATS-related checks."
    )

    resume_text = st.session_state.resume_text

    if not resume_text:

        st.warning(
            "Please upload and analyze your resume first "
            "from the Resume Analysis page."
        )

        return

    # -----------------------------------------------
    # AI FULL RESUME REVIEW
    # -----------------------------------------------

    st.subheader("🧠 AI-Powered Full Resume Review")

    st.write(
        "Get an AI-generated review of your complete resume, including "
        "strengths, weak areas, missing information, ATS suggestions "
        "and a practical improvement action plan."
    )

    review_target_role = st.text_input(
        "Review Target Job Role",
        value=(
            st.session_state.get("target_role")
            or "Software Engineer"
        ),
        key="full_review_target_role",
        placeholder="Example: Python Developer"
    )

    review_experience_level = st.selectbox(
        "Review Experience Level",
        [
            "Fresher",
            "Beginner",
            "Intermediate",
            "Experienced"
        ],
        key="full_review_experience_level"
    )

    if st.button(
        "🔍 Review My Full Resume with AI",
        type="primary",
        key="full_resume_review_button"
    ):

        if not review_target_role.strip():

            st.error(
                "Please enter your target job role."
            )

        else:

            try:

                with st.spinner(
                    "AI is reviewing your complete resume..."
                ):

                    review_result = review_full_resume(
                        resume_text,
                        target_role=review_target_role,
                        experience_level=review_experience_level
                    )

                st.session_state.ai_resume_review_result = (
                    review_result
                )

            except Exception as error:

                st.session_state.ai_resume_review_result = {
                    "success": False,
                    "error": str(error)
                }

    ai_resume_review_result = (
        st.session_state.ai_resume_review_result
    )

    if ai_resume_review_result:

        if ai_resume_review_result.get("success"):

            st.success(
                "Your AI resume review is ready!"
            )

            st.markdown(
                "### 📋 Full Resume Review Report"
            )

            st.markdown(
                ai_resume_review_result.get("review", "")
            )

            st.caption(
                "AI feedback is advisory. Verify every suggestion "
                "and ensure your resume remains accurate and truthful."
            )

        else:

            st.error(
                "AI resume review failed: "
                + ai_resume_review_result.get(
                    "error",
                    "Unknown error"
                )
            )

    st.markdown("---")

    # -----------------------------------------------
    # RESUME IMPROVEMENT SCORE
    # -----------------------------------------------

    st.subheader("🏆 Resume Improvement Score")

    improvement_score = calculate_resume_improvement_score(
        resume_text
    )

    ats_results = analyze_ats_friendliness(
        resume_text
    )

    col1, col2 = st.columns(2)

    with col1:

        show_metric(
            "Resume Improvement Score",
            f"{improvement_score}/100"
        )

    with col2:

        show_metric(
            "Basic ATS Check Score",
            f"{ats_results['score']}/100"
        )

    st.progress(
        max(
            0.0,
            min(1.0, float(improvement_score) / 100)
        )
    )

    st.caption(
        "These are rule-based guidance scores, not official ATS scores."
    )

    st.markdown("---")

    # -----------------------------------------------
    # SECTION DETECTION
    # -----------------------------------------------

    st.subheader("📂 Resume Section Analysis")

    detected_sections, missing_sections = (
        detect_resume_sections(resume_text)
    )

    col1, col2 = st.columns(2)

    with col1:

        st.write("**Detected Sections**")

        for section in detected_sections:
            st.success(f"✓ {section}")

    with col2:

        st.write("**Potentially Missing Sections**")

        for section in missing_sections:
            st.warning(f"⚠️ {section}")

    st.markdown("---")

    # -----------------------------------------------
    # ACHIEVEMENT ANALYSIS
    # -----------------------------------------------

    st.subheader("🏅 Achievement Analysis")

    achievement_analysis = analyze_achievements(
        resume_text
    )

    col1, col2 = st.columns(2)

    with col1:

        show_metric(
            "Numbers Found",
            achievement_analysis["numbers_found"]
        )

    with col2:

        show_metric(
            "Action Verbs Found",
            len(achievement_analysis["action_verbs_found"])
        )

    st.write("**Detected Action Verbs**")

    if achievement_analysis["action_verbs_found"]:

        st.write(
            ", ".join(
                achievement_analysis["action_verbs_found"]
            )
        )

    else:

        st.warning(
            "No recognized strong action verbs found."
        )

    for suggestion in achievement_analysis["suggestions"]:
        st.info(suggestion)

    st.markdown("---")

    # -----------------------------------------------
    # WEAK PHRASE DETECTION
    # -----------------------------------------------

    st.subheader("📝 Weak Phrase Detection")

    weak_phrases = detect_weak_phrases(
        resume_text
    )

    if weak_phrases:

        st.warning(
            "Potentially weak phrases were found."
        )

        for phrase in weak_phrases:
            st.write(f"🔸 {phrase}")

    else:

        st.success(
            "No listed weak phrases were detected."
        )

    st.markdown("---")

    # -----------------------------------------------
    # ATS FRIENDLINESS
    # -----------------------------------------------

    st.subheader("🤖 Basic ATS Friendliness Checks")

    for check, passed in ats_results["checks"].items():

        if passed:
            st.success(f"✓ {check}")

        else:
            st.warning(f"⚠️ {check}")

    st.markdown("---")

    # -----------------------------------------------
    # ACTION VERB SUGGESTIONS
    # -----------------------------------------------

    st.subheader("💪 Professional Action Verb Suggestions")

    verb_suggestions = get_action_verb_suggestions()

    for weak, strong in verb_suggestions.items():

        st.write(
            f"**{weak}** → {strong}"
        )

    st.markdown("---")

    # -----------------------------------------------
    # IMPROVEMENT CHECKLIST
    # -----------------------------------------------

    st.subheader("✅ Resume Improvement Checklist")

    checklist = generate_improvement_checklist(
        missing_sections,
        achievement_analysis
    )

    for item in checklist:
        st.write(f"☐ {item}")

    st.markdown("---")

    # -----------------------------------------------
    # RULE-BASED BULLET POINT IMPROVER
    # -----------------------------------------------

    st.subheader("✍️ Resume Bullet Point Improver")

    st.write(
        "Enter one of your existing resume bullet points "
        "to receive a more professional version."
    )

    original_bullet = st.text_area(
        "Enter Your Resume Bullet Point",
        placeholder=(
            "Example: Worked on a Python project for college."
        ),
        height=120,
        key="rule_based_bullet_input"
    )

    if st.button(
        "✨ Improve Bullet Point",
        type="primary",
        key="rule_based_bullet_button"
    ):

        if not original_bullet.strip():

            st.error(
                "Please enter a bullet point."
            )

        else:

            try:

                result = improve_resume_bullet_rule_based(
                    original_bullet
                )

                st.session_state.bullet_result = result

            except Exception as error:

                st.error(
                    f"Bullet improvement failed: {error}"
                )

    bullet_result = st.session_state.bullet_result

    if bullet_result:

        st.markdown("### Before Improvement")

        st.info(
            bullet_result.get("original_text", "")
        )

        st.markdown("### After Improvement")

        st.success(
            bullet_result.get("improved_text", "")
        )

        st.markdown("### Suggestions")

        for suggestion in bullet_result.get("suggestions", []):
            st.write(f"👉 {suggestion}")

        if bullet_result.get("has_measurable_result"):

            st.success(
                "A measurable result was detected."
            )

        else:

            st.warning(
                "Consider adding a measurable result if accurate."
            )

        st.caption(
            "Review the suggested wording and ensure it truthfully "
            "represents your actual work."
        )

    st.markdown("---")

    # -----------------------------------------------
    # REAL AI BULLET POINT IMPROVER
    # -----------------------------------------------

    st.subheader("🤖 Real AI Resume Bullet Improver")

    st.write(
        "Use the OpenAI API to rewrite a resume bullet point "
        "for your target role. The AI must preserve your actual "
        "experience and must not invent achievements or metrics."
    )

    ai_target_role = st.text_input(
        "AI Target Job Role",
        value=(
            st.session_state.get("target_role")
            or "Software Engineer"
        ),
        key="ai_bullet_target_role",
        placeholder="Example: Python Developer"
    )

    ai_experience_level = st.selectbox(
        "AI Experience Level",
        [
            "Fresher",
            "Beginner",
            "Intermediate",
            "Experienced"
        ],
        index=0,
        key="ai_bullet_experience_level"
    )

    ai_original_bullet = st.text_area(
        "Resume Bullet Point for AI Improvement",
        placeholder=(
            "Example: Worked on a Python project for college."
        ),
        height=120,
        key="ai_original_bullet"
    )

    if st.button(
        "🚀 Improve with OpenAI",
        type="primary",
        key="improve_with_openai_button"
    ):

        if not ai_original_bullet.strip():

            st.error(
                "Please enter a resume bullet point."
            )

        elif not ai_target_role.strip():

            st.error(
                "Please enter your target job role."
            )

        else:

            try:

                with st.spinner(
                    "OpenAI is improving your resume bullet..."
                ):

                    ai_result = improve_resume_bullet_ai(
                        ai_original_bullet,
                        target_role=ai_target_role,
                        experience_level=ai_experience_level
                    )

                st.session_state.ai_bullet_result = ai_result

            except Exception as error:

                st.session_state.ai_bullet_result = {
                    "success": False,
                    "error": str(error)
                }

    ai_bullet_result = st.session_state.ai_bullet_result

    if ai_bullet_result:

        if ai_bullet_result.get("success"):

            st.markdown("### Original Bullet Point")

            st.info(
                ai_bullet_result.get("original_text", "")
            )

            st.markdown("### OpenAI-Improved Bullet Point")

            st.success(
                ai_bullet_result.get("improved_text", "")
            )

            st.caption(
                "AI-generated wording is a suggestion. Verify every detail "
                "and use it only if it accurately describes your work."
            )

        else:

            st.error(
                "AI improvement failed: "
                + ai_bullet_result.get(
                    "error",
                    "Unknown error"
                )
            )


# =========================================================
# CAREER HISTORY PAGE
# =========================================================

def career_history_page():

    show_header()

    st.markdown(
        '<div class="section-title">🗂️ Career Analysis History</div>',
        unsafe_allow_html=True
    )

    try:

        history = get_analysis_history()

    except Exception as error:

        st.error(
            f"Could not load career history: {error}"
        )

        return

    if not history:

        st.info(
            "No career analysis history available yet. "
            "Analyze your resume to create your first record."
        )

        return

    df = pd.DataFrame(history)

    st.subheader("📋 Previous Analyses")

    display_columns = [
        column for column in [
            "id",
            "target_role",
            "experience_level",
            "tfidf_score",
            "semantic_score",
            "coverage_percentage",
            "created_at"
        ]
        if column in df.columns
    ]

    if display_columns:

        st.dataframe(
            df[display_columns],
            width="stretch",
            hide_index=True
        )

    st.markdown("---")

    st.subheader("🔍 View Analysis Details")

    selected_id = st.selectbox(
        "Select Analysis Record",
        df["id"].tolist()
    )

    selected_record = next(
        (
            record for record in history
            if record.get("id") == selected_id
        ),
        None
    )

    if selected_record:

        st.write(
            "**Target Role:**",
            selected_record.get("target_role", "N/A")
        )

        st.write(
            "**Experience Level:**",
            selected_record.get("experience_level", "N/A")
        )

        st.write(
            "**TF-IDF Match Score:**",
            selected_record.get("tfidf_score", "N/A")
        )

        st.write(
            "**Semantic Match Score:**",
            selected_record.get("semantic_score", "N/A")
        )

        st.write(
            "**Skill Coverage:**",
            selected_record.get("coverage_percentage", "N/A")
        )

        st.write("**Matched Skills:**")

        st.write(
            ", ".join(
                selected_record.get("matched_skills", [])
            )
        )

        st.write("**Missing Skills:**")

        st.write(
            ", ".join(
                selected_record.get("missing_skills", [])
            )
        )

    st.markdown("---")

    st.subheader("🗑️ Manage History")

    if st.button(
        "Delete Selected Record"
    ):

        try:

            delete_analysis(selected_id)

            st.success(
                "Selected record deleted."
            )

            st.rerun()

        except Exception as error:

            st.error(
                f"Could not delete record: {error}"
            )

    if st.checkbox(
        "I understand that clearing history cannot be undone"
    ):

        if st.button(
            "Clear All Career History",
            type="secondary"
        ):

            try:

                clear_analysis_history()

                st.success(
                    "All career history has been cleared."
                )

                st.rerun()

            except Exception as error:

                st.error(
                    f"Could not clear history: {error}"
                )
                # =========================================================
# CAREER ANALYTICS DASHBOARD - VERSION 10.1
# =========================================================

def career_analytics_dashboard():

    show_header()

    st.markdown(
        '<div class="section-title">📊 Career Analytics Dashboard</div>',
        unsafe_allow_html=True
    )

    try:

        history = get_analysis_history()

    except Exception as error:

        st.error(
            f"Could not load analytics: {error}"
        )

        return

    if not history:

        st.info(
            "Complete at least one resume analysis "
            "to view career analytics."
        )

        return

    df = pd.DataFrame(history)

    # -----------------------------------------------
    # NORMALIZE HISTORY COLUMN NAMES
    # -----------------------------------------------

    column_aliases = {
        "match_score": "tfidf_score",
        "semantic_match_score": "semantic_score",
        "skill_coverage": "coverage_percentage"
    }

    for old_name, new_name in column_aliases.items():

        if new_name not in df.columns and old_name in df.columns:

            df[new_name] = df[old_name]

    required_columns = [
        "tfidf_score",
        "semantic_score",
        "coverage_percentage"
    ]

    for column in required_columns:

        if column not in df.columns:
            df[column] = 0

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        ).fillna(0)

    if "created_at" in df.columns:

        df["created_at"] = pd.to_datetime(
            df["created_at"],
            errors="coerce"
        )

    else:

        df["created_at"] = pd.NaT

    # -----------------------------------------------
    # NORMALIZE TARGET ROLES
    # -----------------------------------------------

    if "target_role" not in df.columns:
        df["target_role"] = "Unknown"

    df["target_role"] = (
        df["target_role"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    df["role_key"] = df["target_role"].str.casefold()

    role_display_map = {}

    for role_key, role_group in df.groupby("role_key"):

        variants = (
            role_group["target_role"]
            .drop_duplicates()
            .tolist()
        )

        preferred = next(
            (
                role for role in variants
                if role == role.title()
            ),
            variants[0]
        )

        role_display_map[role_key] = preferred

    df["target_role"] = df["role_key"].map(
        role_display_map
    )

    # -----------------------------------------------
    # NORMALIZE EXPERIENCE LEVELS
    # -----------------------------------------------

    if "experience_level" not in df.columns:
        df["experience_level"] = "Unknown"

    df["experience_level"] = (
        df["experience_level"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
    )

    # -----------------------------------------------
    # FILTERS
    # -----------------------------------------------

    st.subheader("🔎 Filter Analysis Records")

    col1, col2 = st.columns(2)

    with col1:

        roles = sorted(
            df["target_role"].unique().tolist()
        )

        selected_roles = st.multiselect(
            "Filter by Target Role",
            roles,
            default=roles
        )

    with col2:

        levels = sorted(
            df["experience_level"].unique().tolist()
        )

        selected_levels = st.multiselect(
            "Filter by Experience Level",
            levels,
            default=levels
        )

    filtered = df[
        df["target_role"].isin(selected_roles)
        &
        df["experience_level"].isin(selected_levels)
    ].copy()

    if filtered.empty:

        st.warning(
            "No records match the selected filters."
        )

        return

    # -----------------------------------------------
    # KPI CARDS
    # -----------------------------------------------

    st.markdown("---")

    st.subheader("📌 Career Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        show_metric(
            "Total Analyses",
            len(filtered)
        )

    with col2:

        show_metric(
            "Average TF-IDF Match",
            f"{filtered['tfidf_score'].mean():.2f}%"
        )

    with col3:

        show_metric(
            "Average Semantic Score",
            f"{filtered['semantic_score'].mean():.2f}%"
        )

    with col4:

        show_metric(
            "Average Skill Coverage",
            f"{filtered['coverage_percentage'].mean():.2f}%"
        )

    # -----------------------------------------------
    # MATCH SCORE TREND
    # -----------------------------------------------

    st.markdown("---")

    st.subheader("📈 Resume Match Score Trend")

    trend = filtered.dropna(
        subset=["created_at"]
    ).sort_values("created_at")

    if not trend.empty:

        trend_long = trend.melt(
            id_vars=["created_at"],
            value_vars=[
                "tfidf_score",
                "semantic_score"
            ],
            var_name="Metric",
            value_name="Score"
        )

        trend_long["Metric"] = trend_long["Metric"].map({
            "tfidf_score": "TF-IDF Match",
            "semantic_score": "Semantic Match"
        })

        trend_chart = px.line(
            trend_long,
            x="created_at",
            y="Score",
            color="Metric",
            markers=True,
            title="Resume Match Score History",
            labels={
                "created_at": "Analysis Date",
                "Score": "Score (%)"
            }
        )

        st.plotly_chart(
            trend_chart,
            use_container_width=True
        )

    else:

        st.info(
            "No dated records are available for a trend chart."
        )

    # -----------------------------------------------
    # SKILL COVERAGE TREND
    # -----------------------------------------------

    st.markdown("---")

    st.subheader("📊 Skill Coverage Trend")

    if not trend.empty:

        coverage_chart = px.area(
            trend,
            x="created_at",
            y="coverage_percentage",
            title="Skill Coverage Over Time",
            labels={
                "created_at": "Analysis Date",
                "coverage_percentage": "Coverage (%)"
            }
        )

        st.plotly_chart(
            coverage_chart,
            use_container_width=True
        )

    else:

        st.info(
            "No skill coverage trend data is available."
        )

    # -----------------------------------------------
    # ROLE COMPARISON
    # -----------------------------------------------

    st.markdown("---")

    st.subheader("🎯 Role-wise Performance Comparison")

    role_comparison = (
        filtered.groupby("target_role", as_index=False)
        .agg(
            tfidf_score=("tfidf_score", "mean"),
            semantic_score=("semantic_score", "mean"),
            coverage_percentage=("coverage_percentage", "mean")
        )
    )

    if not role_comparison.empty:

        comparison_long = role_comparison.melt(
            id_vars="target_role",
            value_vars=[
                "tfidf_score",
                "semantic_score",
                "coverage_percentage"
            ],
            var_name="Metric",
            value_name="Score"
        )

        comparison_long["Metric"] = (
            comparison_long["Metric"].map({
                "tfidf_score": "TF-IDF Match",
                "semantic_score": "Semantic Match",
                "coverage_percentage": "Skill Coverage"
            })
        )

        comparison_chart = px.bar(
            comparison_long,
            x="target_role",
            y="Score",
            color="Metric",
            barmode="group",
            title="Average Performance by Target Role",
            labels={
                "target_role": "Target Role",
                "Score": "Score (%)"
            },
            text_auto=".2f"
        )

        comparison_chart.update_layout(
            legend_title_text="Performance Metric",
            yaxis_title="Score (%)",
            xaxis_title="Target Role"
        )

        st.plotly_chart(
            comparison_chart,
            use_container_width=True
        )

        st.caption(
            "Grouped bars compare each metric independently. "
            "The values are not added together."
        )

    else:

        st.info(
            "No role comparison data available."
        )

    # -----------------------------------------------
    # SKILL FREQUENCY
    # -----------------------------------------------

    st.markdown("---")

    st.subheader("🧠 Skill Analysis")

    matched_frequency = {}
    missing_frequency = {}

    for _, record in filtered.iterrows():

        matched = record.get(
            "matched_skills",
            []
        )

        missing = record.get(
            "missing_skills",
            []
        )

        if isinstance(matched, str):

            try:
                matched = json.loads(matched)

            except (json.JSONDecodeError, TypeError):
                matched = []

        if isinstance(missing, str):

            try:
                missing = json.loads(missing)

            except (json.JSONDecodeError, TypeError):
                missing = []

        if not isinstance(matched, list):
            matched = []

        if not isinstance(missing, list):
            missing = []

        for skill in matched:

            matched_frequency[skill] = (
                matched_frequency.get(skill, 0) + 1
            )

        for skill in missing:

            missing_frequency[skill] = (
                missing_frequency.get(skill, 0) + 1
            )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            "#### ✅ Most Frequently Matched Skills"
        )

        if matched_frequency:

            matched_df = pd.DataFrame(
                list(matched_frequency.items()),
                columns=["Skill", "Count"]
            ).sort_values(
                "Count",
                ascending=False
            ).set_index("Skill")

            st.bar_chart(
                matched_df.head(10),
                use_container_width=True
            )

        else:

            st.info(
                "No matched skill data available."
            )

    with col2:

        st.markdown(
            "#### ❌ Most Frequently Missing Skills"
        )

        if missing_frequency:

            missing_df = pd.DataFrame(
                list(missing_frequency.items()),
                columns=["Skill", "Count"]
            ).sort_values(
                "Count",
                ascending=False
            ).set_index("Skill")

            st.bar_chart(
                missing_df.head(10),
                use_container_width=True
            )

        else:

            st.info(
                "No missing skill data available."
            )

    # -----------------------------------------------
    # DETAILED RECORDS
    # -----------------------------------------------

    st.markdown("---")

    st.subheader("📋 Detailed Career Analysis Records")

    display_df = filtered.drop(
        columns=["role_key"],
        errors="ignore"
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# FOOTER - VERSION 10.1
# =========================================================

def show_footer():

    st.markdown("---")

    st.markdown(
        """
        <div style="
            text-align: center;
            color: #64748b;
            padding: 20px 10px;
        ">
            <h3 style="color: #4f46e5;">
                🎯 SkillSync AI
            </h3>

            <p>
                AI-Powered Resume Intelligence &
                Personalized Career Gap Analyzer
            </p>

            <p>
                © 2026 SkillSync AI |
                Version 10.1 |
                Built with Python and Streamlit
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# MAIN APPLICATION ROUTING
# =========================================================

def main():

    page = show_sidebar()

    if page == "Dashboard":

        dashboard_page()

    elif page == "Resume Analysis":

        resume_analysis_page()

    elif page == "Skill Gap Analysis":

        skill_gap_page()

    elif page == "Learning Roadmap":

        learning_roadmap_page()

    elif page == "Progress Tracker":

        progress_tracker_page()

    elif page == "Resume Improvement":

        resume_improvement_page()

    elif page == "Career Analysis History":

        career_history_page()

    elif page == "Career Analytics Dashboard":

        career_analytics_dashboard()

    show_footer()


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    main()