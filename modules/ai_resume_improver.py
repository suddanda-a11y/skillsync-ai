
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI



PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE)

MODEL_NAME = "gpt-6-luna"


def get_openai_api_key():
    # First, check the local .env file or environment.
    api_key = os.getenv("OPENAI_API_KEY")

    if api_key:
        return api_key

    # If unavailable, check Streamlit Cloud secrets.
    try:
        import streamlit as st
        return st.secrets["OPENAI_API_KEY"]

    except Exception:
        return None


def get_openai_client():

    api_key = get_openai_api_key()

    if not api_key:
        raise ValueError(
            "OpenAI API key not found. "
            "Configure OPENAI_API_KEY in .env "
            "or Streamlit Cloud secrets."
        )

    return OpenAI(api_key=api_key)



# --------------------------------------------------
# FEATURE 1: AI RESUME BULLET IMPROVER
# --------------------------------------------------

def improve_resume_bullet(
    original_text,
    target_role="Software Engineer",
    experience_level="Fresher"
):

    if not original_text or not original_text.strip():
        return {
            "success": False,
            "error": "Please enter a resume bullet point."
        }

    try:

        client = get_openai_client()

        instructions = """
        You are an expert professional resume writer.

        Improve the user's resume bullet point.

        Rules:
        1. Use professional and clear language.
        2. Start with a strong action verb where appropriate.
        3. Make the sentence concise and ATS-friendly.
        4. Preserve the original meaning.
        5. Never invent achievements, numbers, metrics,
           tools, technologies, responsibilities, or results.
        6. Do not change the actual experience.
        7. Return only the improved bullet point.
        """

        user_input = f"""
        Target Job Role: {target_role}
        Experience Level: {experience_level}

        Original Bullet Point:
        {original_text}

        Improve this bullet point.
        """

        response = client.responses.create(
            model=MODEL_NAME,
            instructions=instructions,
            input=user_input
        )

        improved_text = response.output_text.strip()

        if not improved_text:
            return {
                "success": False,
                "error": "The AI returned an empty response."
            }

        return {
            "success": True,
            "original_text": original_text,
            "improved_text": improved_text,
            "target_role": target_role,
            "experience_level": experience_level
        }

    except Exception as error:

        return {
            "success": False,
            "error": f"AI improvement failed: {str(error)}"
        }


# --------------------------------------------------
# FEATURE 2: AI FULL RESUME ANALYZER
# --------------------------------------------------

def analyze_full_resume(
    resume_text,
    target_role="Software Engineer",
    experience_level="Fresher"
):

    if not resume_text or not resume_text.strip():
        return {
            "success": False,
            "error": "Please upload a resume containing readable text."
        }

    if len(resume_text.strip()) < 50:
        return {
            "success": False,
            "error": "The resume text is too short to analyze."
        }

    try:

        client = get_openai_client()

        # Avoid sending excessively large resume text.
        resume_content = resume_text[:20000]

        instructions = """
        You are an expert resume analyst, ATS consultant,
        and professional career coach.

        Analyze the complete resume according to the
        candidate's target job role and experience level.

        Return ONLY a valid JSON object.

        Use exactly these JSON keys:

        {
            "overall_assessment": "A clear assessment of the resume",
            "strengths": [
                "Strength 1",
                "Strength 2"
            ],
            "weaknesses": [
                "Weakness 1",
                "Weakness 2"
            ],
            "ats_recommendations": [
                "ATS recommendation 1",
                "ATS recommendation 2"
            ],
            "section_feedback": {
                "Contact Information": "Feedback",
                "Professional Summary": "Feedback",
                "Technical Skills": "Feedback",
                "Education": "Feedback",
                "Projects": "Feedback",
                "Experience": "Feedback",
                "Certifications": "Feedback"
            },
            "improvement_suggestions": [
                "Actionable suggestion 1",
                "Actionable suggestion 2"
            ]
        }

        Important rules:

        1. Analyze only the information present in the resume.
        2. Never invent qualifications, skills, experience,
           projects, achievements, or certifications.
        3. Do not assume that a missing section is present.
        4. Identify missing or weak sections honestly.
        5. Give practical and specific recommendations.
        6. Consider the target job role.
        7. Keep feedback clear and beginner-friendly.
        8. Do not claim that the resume will pass an ATS.
        9. Do not invent an ATS score.
        10. If a section is absent, clearly mention that.
        11. Return valid JSON only, without Markdown fences.
        """

        user_input = f"""
        TARGET JOB ROLE:
        {target_role}

        EXPERIENCE LEVEL:
        {experience_level}

        RESUME CONTENT:
        {resume_content}

        Analyze this complete resume and return the
        requested JSON response.
        """

        response = client.responses.create(
            model=MODEL_NAME,
            instructions=instructions,
            input=user_input
        )

        ai_output = response.output_text.strip()

        if not ai_output:
            return {
                "success": False,
                "error": "The AI returned an empty analysis."
            }

        # Remove Markdown code fences if returned.
        if ai_output.startswith("```"):
            ai_output = ai_output.replace("```json", "", 1)
            ai_output = ai_output.replace("```", "")
            ai_output = ai_output.strip()

        analysis = json.loads(ai_output)

        required_keys = [
            "overall_assessment",
            "strengths",
            "weaknesses",
            "ats_recommendations",
            "section_feedback",
            "improvement_suggestions"
        ]

        for key in required_keys:
            if key not in analysis:
                raise ValueError(
                    f"AI response is missing the '{key}' field."
                )

        return {
            "success": True,
            "target_role": target_role,
            "experience_level": experience_level,
            "analysis": analysis
        }

    except json.JSONDecodeError:

        return {
            "success": False,
            "error": "The AI returned an invalid analysis format. Please try again."
        }

    except Exception as error:

        return {
            "success": False,
            "error": f"Full resume analysis failed: {str(error)}"
        }
