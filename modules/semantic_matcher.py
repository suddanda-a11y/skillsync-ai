from sentence_transformers import SentenceTransformer, util

# Load the AI model only once
_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")

    return _model


def calculate_semantic_match_score(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        raise ValueError("Resume and job description cannot be empty.")

    model = get_model()

    # Convert both texts into numerical embeddings
    embeddings = model.encode(
        [resume_text, job_description],
        convert_to_tensor=True
    )

    # Calculate semantic similarity
    similarity = util.cos_sim(
        embeddings[0],
        embeddings[1]
    ).item()

    # Convert to a 0–100 similarity indicator
    score = max(0, min(similarity * 100, 100))

    return round(score, 2)