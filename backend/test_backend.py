import asyncio
import sys
import os

# Add backend and ml to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ml"))

from backend.github_service import fetch_github_profile_data
from backend.feature_engineering import extract_features
from backend.predictor import predict_score
from backend.recommendations import generate_recommendations


async def test_analyzer(username="octocat"):
    print(f"\n--- Testing GitScore Pipeline for @{username} ---")
    raw_data = await fetch_github_profile_data(username)
    print(f"Fetched profile: {raw_data['user'].get('login')} (Public repos: {len(raw_data['repos'])})")

    extracted = extract_features(raw_data)
    print(f"Extracted {len(extracted['features'])} features.")
    print("Overview:", extracted["overview"])
    print("Breakdown:", extracted["breakdown"])

    pred = predict_score(extracted["feature_vector"], extracted["breakdown"])
    print(f"Predicted Score: {pred['score']} / 100 ({pred['grade']})")
    print(f"Verdict: {pred['verdict']}")

    recs = generate_recommendations(extracted["features"], extracted["overview"])
    print(f"Generated {len(recs)} Recommendations:")
    for r in recs:
        print(f" - [{r['priority']}] {r['title']}: {r['description']}")


if __name__ == "__main__":
    asyncio.run(test_analyzer("octocat"))
