
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE)

API_KEY = os.getenv("OPENAI_API_KEY")


def review_full_resume(resume_text, target_role="Software Engineer",
                       experience_level="Fresher"):

    if not resume_text or not resume_text.strip():
        return {
            "success": False,
            "error": "Please upload a resume containing readable text."
        }

    if not API_KEY:
        return {
            "success": False,
            "error": "OpenAI API key not found. Check your .env file."
        }

    try:
        client = OpenAI(api_key=API_KEY)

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

        user_input = f"""
        Target Job Role: {target_role}
        Experience Level: {experience_level}

        Resume Content:
        {resume_text}

        Review this resume thoroughly.
        """

        response = client.responses.create(
            model="gpt-6-luna",
            instructions=instructions,
            input=user_input
        )

        review = response.output_text.strip()

        if not review:
            return {
                "success": False,
                "error": "The AI returned an empty review. Please try again."
            }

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
