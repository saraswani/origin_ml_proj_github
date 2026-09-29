import os
import time
import httpx
from typing import Dict, Any, List, Optional
from dotenv import load_dotenv

load_dotenv()

GITHUB_API_BASE = "https://api.github.com"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()

# In-memory cache: username -> (timestamp, data)
_CACHE: Dict[str, tuple[float, Dict[str, Any]]] = {}
CACHE_TTL_SECONDS = 900  # 15 minutes cache


class GitHubAPIError(Exception):
    def __init__(self, status_code: int, message: str, details: Optional[str] = None):
        self.status_code = status_code
        self.message = message
        self.details = details
        super().__init__(message)


def _get_headers() -> Dict[str, str]:
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "GitScore-Profile-Analyzer"
    }
    if GITHUB_TOKEN:
        headers["Authorization"] = f"token {GITHUB_TOKEN}"
    return headers


async def fetch_github_profile_data(username: str) -> Dict[str, Any]:
    """
    Fetches public profile data, public repositories, and public activity signals from GitHub API.
    Handles rate limits, missing profiles, and empty accounts cleanly.
    """
    clean_user = username.strip().lower()
    now = time.time()
    
    # Check cache first
    if clean_user in _CACHE:
        cached_time, cached_data = _CACHE[clean_user]
        if now - cached_time < CACHE_TTL_SECONDS:
            return cached_data

    headers = _get_headers()
    timeout = httpx.Timeout(12.0, connect=5.0)

    async with httpx.AsyncClient(headers=headers, timeout=timeout, follow_redirects=True) as client:
        # 1. Fetch user profile
        user_url = f"{GITHUB_API_BASE}/users/{clean_user}"
        try:
            user_resp = await client.get(user_url)
        except httpx.RequestError as e:
            raise GitHubAPIError(
                status_code=503,
                message="Unable to reach GitHub API. Please check your network connection.",
                details=str(e)
            )

        if user_resp.status_code == 404:
            raise GitHubAPIError(
                status_code=404,
                message=f"GitHub profile '@{username}' was not found. Please verify the username.",
                details="User not found"
            )
        elif user_resp.status_code == 403 or user_resp.status_code == 429:
            # Check rate limit headers
            rate_limit_remaining = user_resp.headers.get("x-ratelimit-remaining", "0")
            if rate_limit_remaining == "0" or "rate limit" in user_resp.text.lower():
                raise GitHubAPIError(
                    status_code=429,
                    message="GitHub API rate limit reached. Please try again in a few minutes or provide a GITHUB_TOKEN.",
                    details="Rate limit exceeded"
                )
            raise GitHubAPIError(
                status_code=403,
                message="Access to GitHub API was forbidden.",
                details=user_resp.text
            )
        elif user_resp.status_code != 200:
            raise GitHubAPIError(
                status_code=user_resp.status_code,
                message="An unexpected error occurred while communicating with GitHub.",
                details=user_resp.text
            )

        user_data = user_resp.json()

        # 2. Fetch public repositories (up to 100 recent repos)
        repos_url = f"{GITHUB_API_BASE}/users/{clean_user}/repos?per_page=100&sort=pushed&direction=desc"
        repos_data: List[Dict[str, Any]] = []
        try:
            repos_resp = await client.get(repos_url)
            if repos_resp.status_code == 200:
                repos_data = repos_resp.json()
        except httpx.RequestError:
            repos_data = []

        # 3. Check for profile README repository (username/username)
        has_profile_readme = False
        try:
            readme_url = f"{GITHUB_API_BASE}/repos/{clean_user}/{clean_user}/readme"
            readme_resp = await client.get(readme_url)
            if readme_resp.status_code == 200:
                has_profile_readme = True
        except Exception:
            has_profile_readme = False

        # 4. Fetch recent public events for activity estimation
        events_data: List[Dict[str, Any]] = []
        try:
            events_url = f"{GITHUB_API_BASE}/users/{clean_user}/events/public?per_page=30"
            events_resp = await client.get(events_url)
            if events_resp.status_code == 200:
                events_data = events_resp.json()
        except Exception:
            events_data = []

        result = {
            "user": user_data,
            "repos": repos_data,
            "has_profile_readme": has_profile_readme,
            "events": events_data,
            "fetched_at": now
        }

        # Cache result
        _CACHE[clean_user] = (now, result)
        return result
