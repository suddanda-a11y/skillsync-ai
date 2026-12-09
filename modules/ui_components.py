
import streamlit as st


def load_custom_css():
    st.markdown("""
    <style>
    .main {
        background-color: #f8fafc;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 36px;
        font-weight: 800;
        color: #2563eb;
        margin-bottom: 5px;
    }

    .sub-title {
        font-size: 16px;
        color: #64748b;
        margin-bottom: 25px;
    }

    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        margin-bottom: 10px;
    }

    .metric-label {
        color: #64748b;
        font-size: 14px;
        font-weight: 600;
    }

    .metric-value {
        color: #1e293b;
        font-size: 28px;
        font-weight: 800;
    }

    .section-heading {
        color: #1e40af;
        font-size: 23px;
        font-weight: 700;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    .info-card {
        background-color: white;
        padding: 18px;
        border-radius: 10px;
        border: 1px solid #e2e8f0;
        margin-bottom: 12px;
    }

    .footer {
        text-align: center;
        color: #64748b;
        font-size: 13px;
        padding: 20px;
        margin-top: 30px;
    }
    </style>
    """, unsafe_allow_html=True)


def show_header():
    st.markdown(
        '<div class="main-title">🎯 SkillSync AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">'
        'AI-Powered Resume Intelligence & Personalized Career Gap Analyzer'
        '</div>',
        unsafe_allow_html=True
    )


def show_metric_card(label, value):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def show_section_heading(title):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )


def show_sidebar():
    st.sidebar.title("🎯 SkillSync AI")
    st.sidebar.caption("Career Intelligence Platform")

    st.sidebar.divider()

    pages = [
        "Dashboard",
        "Resume Analysis",
        "Skill Gap Analysis",
        "Learning Roadmap",
        "Progress Tracker",
        "Resume Improvement",
        "Career Analysis History"
        "Career Analytics Dashboard"
    ]

    selected_page = st.sidebar.radio(
        "Navigation",
        pages,
        key="skillsync_navigation"
    )

    st.sidebar.divider()

    st.sidebar.info(
        "Analyze your resume, identify skill gaps, "
        "and build your personalized career roadmap."
    )

    return selected_page
