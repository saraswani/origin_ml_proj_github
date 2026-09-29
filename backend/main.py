import os
import sys
import re
from fastapi import FastAPI, HTTPException, Path
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from dotenv import load_dotenv

# Ensure backend and ml directories are accessible
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
ml_dir = os.path.join(parent_dir, "ml")

if current_dir not in sys.path:
    sys.path.insert(0, current_dir)
if ml_dir not in sys.path:
    sys.path.insert(0, ml_dir)

try:
    from backend.github_service import fetch_github_profile_data, GitHubAPIError
    from backend.feature_engineering import extract_features
    from backend.predictor import predict_score
    from backend.recommendations import generate_recommendations
except ImportError:
    from github_service import fetch_github_profile_data, GitHubAPIError
    from feature_engineering import extract_features
    from predictor import predict_score
    from recommendations import generate_recommendations

load_dotenv()


app = FastAPI(
    title="GitScore API",
    description="ML-Powered GitHub Profile Score Analyzer API",
    version="1.0.0"
)

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

USERNAME_REGEX = re.compile(r"^[a-zA-Z0-9](?:[a-zA-Z0-9]|-(?=[a-zA-Z0-9])){0,38}$")


class AnalyzeRequest(BaseModel):
    username: str = Field(..., description="GitHub username to analyze", min_length=1, max_length=39)


class HealthResponse(BaseModel):
    status: str
    version: str
    model_loaded: bool


@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    from predictor import get_model
    try:
        model = get_model()
        model_loaded = model is not None
    except Exception:
        model_loaded = False

    return {
        "status": "healthy",
        "version": "1.0.0",
        "model_loaded": model_loaded
    }


def _validate_username(username: str) -> str:
    cleaned = username.strip()
    
    # Handle full GitHub URLs pasted by users (e.g. https://github.com/octocat or github.com/octocat/)
    if "github.com/" in cleaned:
        cleaned = cleaned.split("github.com/")[-1].strip("/")
    
    # Strip leading @ or trailing /
    cleaned = cleaned.lstrip("@").strip("/")

    if not cleaned:
        raise HTTPException(status_code=400, detail="Username cannot be empty.")
    
    # Standard GitHub username format check
    if not USERNAME_REGEX.match(cleaned):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid GitHub username '{cleaned}'. Username may only contain alphanumeric characters or single hyphens."
        )
    return cleaned



@app.get("/api/github/{username}")
async def get_github_raw(username: str = Path(..., description="GitHub username")):
    cleaned = _validate_username(username)
    try:
        data = await fetch_github_profile_data(cleaned)
        return {
            "username": cleaned,
            "user": data["user"],
            "repo_count": len(data["repos"]),
            "has_profile_readme": data["has_profile_readme"]
        }
    except GitHubAPIError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.post("/api/analyze")
async def analyze_profile(request: AnalyzeRequest):
    cleaned = _validate_username(request.username)
    
    try:
        # Step 1: Fetch public GitHub data
        raw_data = await fetch_github_profile_data(cleaned)
        user_info = raw_data.get("user", {})

        # Step 2: Extract numerical features & category breakdowns
        extracted = extract_features(raw_data)
        features = extracted["features"]
        feature_vector = extracted["feature_vector"]
        breakdown = extracted["breakdown"]
        overview = extracted["overview"]
        top_repos = extracted["top_repositories"]

        # Step 3: Run Random Forest Model prediction
        prediction = predict_score(feature_vector, breakdown)

        # Step 4: Generate tailored recommendations
        recommendations = generate_recommendations(features, overview)

        # Structured response matching specifications
        return {
            "username": cleaned,
            "profile": {
                "name": user_info.get("name") or cleaned,
                "avatar_url": user_info.get("avatar_url") or f"https://github.com/{cleaned}.png",
                "bio": user_info.get("bio") or "",
                "html_url": user_info.get("html_url") or f"https://github.com/{cleaned}",
                "location": user_info.get("location") or "",
                "company": user_info.get("company") or "",
                "blog": user_info.get("blog") or "",
                "created_at": user_info.get("created_at") or "",
                "has_profile_readme": raw_data.get("has_profile_readme", False)
            },
            "score": prediction["score"],
            "grade": prediction["grade"],
            "verdict": prediction["verdict"],
            "model_metadata": {
                "model_name": prediction["model_name"],
                "note": "Score is an experimental benchmark based on public GitHub activity and profile signals. It is not a measure of programming ability."
            },
            "features": {
                "repositories": overview["repositories"],
                "followers": overview["followers"],
                "following": overview["following"],
                "stars": overview["stars"],
                "forks": overview["forks"],
                "languages": overview["languages"],
                "recent_activity": breakdown["activity"],
                "profile_completeness": features["profile_completeness"],
                "repo_license_presence": features["repo_license_presence"],
                "repo_description_completeness": features["repo_description_completeness"]
            },
            "breakdown": {
                "profile": breakdown["profile"],
                "activity": breakdown["activity"],
                "projects": breakdown["projects"],
                "community": breakdown["community"]
            },
            "overview": overview,
            "top_repositories": top_repos,
            "recommendations": recommendations
        }

    except GitHubAPIError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
