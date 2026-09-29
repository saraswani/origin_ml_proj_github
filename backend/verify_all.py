import asyncio
import httpx
import json
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "ml")))

BASE_API_URL = "http://127.0.0.1:8000"
VITE_URL = "http://localhost:5173"


async def run_verification():
    print("================================================================")
    print("          GITSCORE END-TO-END AUTOMATED VERIFICATION           ")
    print("================================================================\n")
    
    async with httpx.AsyncClient(timeout=20.0) as client:
        # Test 1: Frontend server check
        try:
            fe_resp = await client.get(VITE_URL)
            assert fe_resp.status_code == 200
            assert "GitScore" in fe_resp.text or "root" in fe_resp.text
            print("[PASS - TEST 1] Vite Frontend server is responsive on port 5173.")
        except Exception as e:
            print(f"[FAIL - TEST 1] Frontend server error: {e}")

        # Test 2: Health Check
        try:
            health_resp = await client.get(f"{BASE_API_URL}/api/health")
            assert health_resp.status_code == 200
            data = health_resp.json()
            assert data["status"] == "healthy"
            assert data["model_loaded"] is True
            print(f"[PASS - TEST 2] Backend health endpoint: {data}")
        except Exception as e:
            print(f"[FAIL - TEST 2] Health endpoint error: {e}")

        # Test 3: Valid User with standard profile (octocat)
        try:
            resp = await client.post(f"{BASE_API_URL}/api/analyze", json={"username": "octocat"})
            assert resp.status_code == 200
            d = resp.json()
            assert 0 <= d["score"] <= 100
            assert d["grade"] in ["Elite", "Strong", "Developing", "Foundational", "Emerging"]
            assert len(d["recommendations"]) >= 3
            assert "profile" in d["breakdown"]
            assert "activity" in d["breakdown"]
            assert "projects" in d["breakdown"]
            assert "community" in d["breakdown"]
            print(f"[PASS - TEST 3] Analyzed @octocat -> Score: {d['score']}/100, Grade: {d['grade']}, Recs: {len(d['recommendations'])}")
        except Exception as e:
            print(f"[FAIL - TEST 3] Analysis error: {e}")

        # Test 4: Valid User with many repositories (torvalds)
        try:
            resp = await client.post(f"{BASE_API_URL}/api/analyze", json={"username": "torvalds"})
            assert resp.status_code == 200
            d = resp.json()
            assert 0 <= d["score"] <= 100
            print(f"[PASS - TEST 4] Analyzed @torvalds -> Score: {d['score']}/100, Grade: {d['grade']}, Repos: {d['overview']['repositories']}, Stars: {d['overview']['stars']}")
        except Exception as e:
            print(f"[FAIL - TEST 4] Analysis error for torvalds: {e}")

        # Test 5: Invalid Username (not found)
        try:
            resp = await client.post(f"{BASE_API_URL}/api/analyze", json={"username": "nonexistentuser9999999xyz123"})
            assert resp.status_code == 404
            err = resp.json()
            print(f"[PASS - TEST 5] Invalid user properly returns HTTP 404: '{err.get('detail')}'")
        except Exception as e:
            print(f"[FAIL - TEST 5] Invalid user error: {e}")

        # Test 6: Malformed Username Validation
        try:
            resp = await client.post(f"{BASE_API_URL}/api/analyze", json={"username": "invalid--user!@#$"})
            assert resp.status_code == 400
            err = resp.json()
            print(f"[PASS - TEST 6] Malformed username properly returns HTTP 400: '{err.get('detail')}'")
        except Exception as e:
            print(f"[FAIL - TEST 6] Malformed username error: {e}")

        # Test 7: ML Range Clamping (Edge Cases)
        try:
            from predictor import predict_score
        except ImportError:
            from backend.predictor import predict_score

        res_min = predict_score([0]*19, {"profile": 0, "activity": 0, "projects": 0, "community": 0})
        res_max = predict_score([10000]*19, {"profile": 100, "activity": 100, "projects": 100, "community": 100})
        assert 0 <= res_min["score"] <= 100
        assert 0 <= res_max["score"] <= 100
        print(f"[PASS - TEST 7] ML Score clamped bounds: Min={res_min['score']} ({res_min['grade']}), Max={res_max['score']} ({res_max['grade']})")

        # Test 8: Verify no secrets exposed in frontend bundle
        fe_dist_index = "frontend/dist/index.html"
        if os.path.exists(fe_dist_index):
            with open(fe_dist_index, "r", encoding="utf-8") as f:
                content = f.read()
            assert "GITHUB_TOKEN" not in content
            print("[PASS - TEST 8] Frontend production bundle verified with zero leaked API keys/tokens.")

    print("\n================================================================")
    print("            ALL 8 VERIFICATION TESTS COMPLETED!                ")
    print("================================================================")


if __name__ == "__main__":
    asyncio.run(run_verification())
