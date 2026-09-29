import os
import sys
import pickle
import numpy as np
from typing import Dict, Any, Tuple

# Ensure ml directory is on path so pickled class definitions can be loaded seamlessly
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
ml_dir = os.path.join(parent_dir, "ml")
if ml_dir not in sys.path:
    sys.path.insert(0, ml_dir)

MODEL_PATH = os.path.join(current_dir, "models", "model.pkl")

_MODEL = None


def get_model():
    global _MODEL
    if _MODEL is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Trained model not found at {MODEL_PATH}. Please run ml/train.py.")
        with open(MODEL_PATH, "rb") as f:
            _MODEL = pickle.load(f)
    return _MODEL


def determine_grade_and_verdict(score: int, breakdown: Dict[str, int]) -> Tuple[str, str]:
    """
    Returns a human-readable grade and analytical summary based on the ML score and breakdown.
    """
    if score >= 85:
        grade = "Elite"
        verdict = "Exceptional GitHub presence with high-impact repositories, strong community reach, and consistent development activity."
    elif score >= 70:
        grade = "Strong"
        verdict = "Your profile has solid project and activity signals, with room to improve documentation and consistency."
    elif score >= 50:
        grade = "Developing"
        verdict = "Good foundational presence with visible projects; increasing documentation, licenses, and recent commit velocity will significantly elevate your score."
    elif score >= 30:
        grade = "Foundational"
        verdict = "Early-stage profile with basic repository setup. Adding project descriptions, READMEs, and active contributions will build strong momentum."
    else:
        grade = "Emerging"
        verdict = "New or low-activity profile with limited public repositories. Populating your profile with completed projects and documentation will establish your presence."

    return grade, verdict


def predict_score(feature_vector: list, breakdown: Dict[str, int]) -> Dict[str, Any]:
    """
    Runs the Random Forest model on the extracted feature vector and returns the score,
    grade, and verdict.
    """
    model = get_model()
    X = np.array([feature_vector], dtype=np.float64)
    raw_pred = model.predict(X)[0]

    # Clamp strictly between 0 and 100
    clamped_score = int(round(float(np.clip(raw_pred, 0.0, 100.0))))
    grade, verdict = determine_grade_and_verdict(clamped_score, breakdown)

    return {
        "score": clamped_score,
        "grade": grade,
        "verdict": verdict,
        "raw_prediction": round(float(raw_pred), 2),
        "model_name": "Random Forest Regressor (scikit-learn / NumPy Ensemble)"
    }
