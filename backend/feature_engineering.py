import math
from datetime import datetime, timezone
from typing import Dict, Any, List, Tuple


FEATURE_NAMES = [
    "followers",
    "following",
    "public_repos",
    "account_age_days",
    "total_stars",
    "total_forks",
    "avg_stars_per_repo",
    "avg_forks_per_repo",
    "recent_updated_repos",
    "pct_recent_updated",
    "active_repos",
    "num_languages",
    "has_profile_readme",
    "has_bio",
    "profile_completeness",
    "repo_description_completeness",
    "repo_license_presence",
    "pct_repos_with_readme",
    "activity_proxy_score"
]


def _parse_iso_date(date_str: str) -> datetime:
    try:
        # Handles '2023-01-01T00:00:00Z'
        return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
    except Exception:
        return datetime.now(timezone.utc)


def extract_features(raw_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Transforms raw GitHub user, repositories, and events data into numerical ML features,
    category sub-scores, and curated repository highlights.
    """
    user = raw_data.get("user", {})
    repos = raw_data.get("repos", [])
    has_profile_readme = 1 if raw_data.get("has_profile_readme") else 0
    events = raw_data.get("events", [])

    now = datetime.now(timezone.utc)

    # 1. User Profile Attributes
    followers = int(user.get("followers", 0))
    following = int(user.get("following", 0))
    public_repos_count = int(user.get("public_repos", len(repos)))
    
    # Account age
    created_at_str = user.get("created_at", "")
    if created_at_str:
        created_at = _parse_iso_date(created_at_str)
        account_age_days = max(1, (now - created_at).days)
    else:
        account_age_days = 365

    # Bio and profile completeness
    bio = user.get("bio") or ""
    has_bio = 1 if len(bio.strip()) > 0 else 0

    profile_fields = [
        bool(user.get("name")),
        bool(user.get("bio")),
        bool(user.get("avatar_url")),
        bool(user.get("location")),
        bool(user.get("blog")),
        bool(user.get("company")),
        bool(user.get("twitter_username")),
        has_profile_readme == 1
    ]
    profile_completeness = round((sum(profile_fields) / len(profile_fields)) * 100.0, 1)

    # 2. Repository Analysis
    total_stars = 0
    total_forks = 0
    languages = set()
    repos_with_desc = 0
    repos_with_license = 0
    recent_updated_repos = 0
    active_repos = 0

    evaluated_repos_count = len(repos)

    scored_repos = []

    for repo in repos:
        stargazers_count = int(repo.get("stargazers_count", 0))
        forks_count = int(repo.get("forks_count", 0))
        total_stars += stargazers_count
        total_forks += forks_count

        lang = repo.get("language")
        if lang:
            languages.add(lang)

        desc = repo.get("description")
        if desc and len(desc.strip()) > 5:
            repos_with_desc += 1

        license_obj = repo.get("license")
        if license_obj and license_obj.get("key"):
            repos_with_license += 1

        # Check update date
        pushed_at_str = repo.get("pushed_at") or repo.get("updated_at") or ""
        days_since_push = 9999
        if pushed_at_str:
            pushed_at = _parse_iso_date(pushed_at_str)
            days_since_push = (now - pushed_at).days

        # Recent update threshold (within 120 days)
        if days_since_push <= 120:
            recent_updated_repos += 1

        if days_since_push <= 180 or stargazers_count > 0 or forks_count > 0:
            active_repos += 1

        # Repository quality calculation for ranking highlights
        # Transparent quality score: stars (35%), freshness (25%), desc (15%), license (15%), forks (10%)
        star_sub = min(35.0, math.log1p(stargazers_count) * 8.0)
        freshness_sub = max(0.0, 25.0 - (days_since_push / 15.0))
        desc_sub = 15.0 if desc else 0.0
        lic_sub = 15.0 if license_obj else 0.0
        fork_sub = min(10.0, math.log1p(forks_count) * 4.0)

        repo_quality_score = star_sub + freshness_sub + desc_sub + lic_sub + fork_sub

        scored_repos.append({
            "name": repo.get("name", "untitled"),
            "full_name": repo.get("full_name", ""),
            "description": repo.get("description") or "No description provided.",
            "stars": stargazers_count,
            "forks": forks_count,
            "language": repo.get("language") or "Code",
            "license": license_obj.get("spdx_id") or license_obj.get("name") if license_obj else None,
            "html_url": repo.get("html_url", ""),
            "updated_at": pushed_at_str,
            "days_since_push": days_since_push,
            "quality_score": round(repo_quality_score, 1)
        })

    # Sort repositories by computed quality score descending
    scored_repos.sort(key=lambda r: r["quality_score"], reverse=True)
    top_repositories = scored_repos[:5]

    num_languages = len(languages)

    if evaluated_repos_count > 0:
        avg_stars_per_repo = round(total_stars / evaluated_repos_count, 2)
        avg_forks_per_repo = round(total_forks / evaluated_repos_count, 2)
        pct_recent_updated = round((recent_updated_repos / evaluated_repos_count) * 100.0, 1)
        repo_description_completeness = round((repos_with_desc / evaluated_repos_count) * 100.0, 1)
        repo_license_presence = round((repos_with_license / evaluated_repos_count) * 100.0, 1)
        # Estimation proxy for readmes based on desc + structure
        pct_repos_with_readme = round(min(100.0, max(20.0, (repos_with_desc * 0.7 + (1.0 if has_profile_readme else 0.0) * 0.3) / evaluated_repos_count * 100.0)), 1)
    else:
        avg_stars_per_repo = 0.0
        avg_forks_per_repo = 0.0
        pct_recent_updated = 0.0
        repo_description_completeness = 0.0
        repo_license_presence = 0.0
        pct_repos_with_readme = 0.0

    # 3. Activity Proxy Calculation from Public Events
    # Event count in recent window + push distribution
    event_count = len(events)
    push_events = sum(1 for e in events if e.get("type") == "PushEvent")
    pr_or_issue_events = sum(1 for e in events if e.get("type") in ("PullRequestEvent", "IssuesEvent", "IssueCommentEvent"))
    
    raw_activity_signal = (
        min(40.0, event_count * 1.5) +
        min(35.0, push_events * 2.5) +
        min(25.0, pr_or_issue_events * 3.0)
    )
    # If no events returned (could be empty or rate limit), use repo recency
    if raw_activity_signal == 0 and evaluated_repos_count > 0:
        raw_activity_signal = pct_recent_updated * 0.7

    activity_proxy_score = round(min(100.0, max(5.0, raw_activity_signal)), 1)

    # Dictionary of numerical features strictly in the exact order for ML model
    feature_dict = {
        "followers": followers,
        "following": following,
        "public_repos": public_repos_count,
        "account_age_days": account_age_days,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "avg_stars_per_repo": avg_stars_per_repo,
        "avg_forks_per_repo": avg_forks_per_repo,
        "recent_updated_repos": recent_updated_repos,
        "pct_recent_updated": pct_recent_updated,
        "active_repos": active_repos,
        "num_languages": num_languages,
        "has_profile_readme": has_profile_readme,
        "has_bio": has_bio,
        "profile_completeness": profile_completeness,
        "repo_description_completeness": repo_description_completeness,
        "repo_license_presence": repo_license_presence,
        "pct_repos_with_readme": pct_repos_with_readme,
        "activity_proxy_score": activity_proxy_score
    }

    feature_vector = [feature_dict[col] for col in FEATURE_NAMES]

    # 4. Dimension Sub-Score Breakdowns (0 - 100)
    # Profile Breakdown
    profile_breakdown = round(min(100.0, max(5.0, (
        profile_completeness * 0.50 +
        (has_profile_readme * 25.0) +
        (has_bio * 15.0) +
        min(10.0, (following / 20.0) * 10.0)
    ))), 1)

    # Activity Breakdown
    activity_breakdown = round(min(100.0, max(5.0, (
        activity_proxy_score * 0.50 +
        pct_recent_updated * 0.35 +
        min(15.0, recent_updated_repos * 3.0)
    ))), 1)

    # Projects Breakdown
    repo_vol = min(100.0, (public_repos_count / 25.0) * 100.0)
    lang_div = min(100.0, (num_languages / 5.0) * 100.0)
    projects_breakdown = round(min(100.0, max(5.0, (
        repo_description_completeness * 0.30 +
        repo_license_presence * 0.25 +
        pct_repos_with_readme * 0.20 +
        repo_vol * 0.15 +
        lang_div * 0.10
    ))), 1)

    # Community Breakdown
    star_sig = min(100.0, math.log1p(total_stars) / math.log1p(2500) * 100.0)
    fork_sig = min(100.0, math.log1p(total_forks) / math.log1p(500) * 100.0)
    follower_sig = min(100.0, math.log1p(followers) / math.log1p(600) * 100.0)
    community_breakdown = round(min(100.0, max(5.0, (
        star_sig * 0.45 +
        follower_sig * 0.35 +
        fork_sig * 0.20
    ))), 1)

    return {
        "features": feature_dict,
        "feature_vector": feature_vector,
        "breakdown": {
            "profile": int(round(profile_breakdown)),
            "activity": int(round(activity_breakdown)),
            "projects": int(round(projects_breakdown)),
            "community": int(round(community_breakdown))
        },
        "overview": {
            "repositories": public_repos_count,
            "followers": followers,
            "following": following,
            "stars": total_stars,
            "forks": total_forks,
            "languages": num_languages,
            "account_age_days": account_age_days,
            "languages_list": sorted(list(languages))
        },
        "top_repositories": top_repositories
    }
