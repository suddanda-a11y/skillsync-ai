
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


# =========================================================
# PROJECT CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

# Load local environment variables
load_dotenv(dotenv_path=ENV_FILE)


# =========================================================
# OPENAI API KEY CONFIGURATION
# Supports local .env and Streamlit Cloud Secrets
# =========================================================

def get_openai_api_key():

    # First, check local environment variables
    api_key = os.getenv("OPENAI_API_KEY")

    if api_key:
        return api_key

    # If unavailable, check Streamlit Cloud Secrets
    try:
        import streamlit as st

        return st.secrets["OPENAI_API_KEY"]

    except Exception:
        return None


# =========================================================
# AI FULL RESUME REVIEW
# =========================================================

def review_full_resume(
    resume_text,
    target_role="Software Engineer",
    experience_level="Fresher"
):

    # Validate resume content
    if not resume_text or not resume_text.strip():

        return {
            "success": False,
            "error": "Please upload a resume containing readable text."
        }

    # Retrieve API key
    api_key = get_openai_api_key()

    if not api_key:

        return {
            "success": False,
            "error": (
                "OpenAI API key not found. "
                "Configure OPENAI_API_KEY in .env "
                "or Streamlit Cloud Secrets."
            )
        }

    try:

        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)

        # AI review instructions
        instructions = """
        You are an expert resume reviewer, ATS specialist and career coach.
        Analyze the provided resume for the target job role.

        Return a structured review with these sections:

        1. Overall Resume Assessment
        2. Professional Strengths
        3. Weak Areas
        4. Missing Information
        5. ATS Compatibility Suggestions
        6. Skills and Technical Improvements
        7. Specific Action Plan

        Give clear, practical and honest feedback.

        Do not invent qualifications, achievements, metrics or experience.
        Do not assume missing information.
        If information is unavailable, explicitly say so.

        Use simple professional language.
        """

        # Prepare resume information
        user_input = f"""
        Target Job Role: {target_role}
        Experience Level: {experience_level}

        Resume Content:
        {resume_text}

        Review this resume thoroughly.
        """

        # Generate AI resume review
        response = client.responses.create(
            model="gpt-6-luna",
            instructions=instructions,
            input=user_input
        )

        # Extract AI response
        review = response.output_text.strip()

        # Validate AI response
        if not review:

            return {
                "success": False,
                "error": "The AI returned an empty review. Please try again."
            }

        # Return successful result
        return {
            "success": True,
            "review": review,
            "target_role": target_role,
            "experience_level": experience_level
        }

    except Exception as error:

        return {
            "success": False,
            "error": f"Resume review failed: {str(error)}"
        }
