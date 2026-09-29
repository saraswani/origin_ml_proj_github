from typing import Dict, Any, List


def generate_recommendations(features: Dict[str, Any], overview: Dict[str, Any]) -> List[Dict[str, str]]:
    """
    Generates 3 to 5 tailored, actionable improvement recommendations directly derived from
    computed feature values and metrics.
    """
    recs: List[Dict[str, str]] = []

    has_profile_readme = features.get("has_profile_readme", 0)
    has_bio = features.get("has_bio", 0)
    profile_completeness = features.get("profile_completeness", 0)
    repo_desc_comp = features.get("repo_description_completeness", 0)
    repo_lic_pres = features.get("repo_license_presence", 0)
    pct_recent_up = features.get("pct_recent_updated", 0)
    pct_readme = features.get("pct_repos_with_readme", 0)
    public_repos = features.get("public_repos", 0)
    num_languages = features.get("num_languages", 0)
    total_stars = features.get("total_stars", 0)
    recent_updated_repos = features.get("recent_updated_repos", 0)

    # 1. Profile README check
    if has_profile_readme == 0:
        recs.append({
            "category": "Profile",
            "priority": "High",
            "title": "Add a special Profile README",
            "description": "Create a repository matching your username to introduce yourself, showcase your featured projects, tech stack, and contact links on your landing page."
        })

    # 2. Bio & Profile metadata completeness
    if has_bio == 0 or profile_completeness < 65:
        recs.append({
            "category": "Profile",
            "priority": "Medium",
            "title": "Complete your developer bio and profile links",
            "description": f"Your profile metadata completeness is currently {profile_completeness}%. Add a concise professional bio, location, blog/website, and social links to build trust."
        })

    # 3. Repository documentation & descriptions
    if public_repos > 0 and repo_desc_comp < 75:
        recs.append({
            "category": "Documentation",
            "priority": "High",
            "title": "Add descriptions to all public repositories",
            "description": f"Only {repo_desc_comp:.0f}% of your repositories have concise descriptions. Clear descriptions help visitors and recruiters understand project purposes in seconds."
        })

    # 4. Open-Source Licenses
    if public_repos > 0 and repo_lic_pres < 60:
        recs.append({
            "category": "Projects",
            "priority": "Medium",
            "title": "Include open-source licenses (e.g. MIT, Apache-2.0)",
            "description": f"Only {repo_lic_pres:.0f}% of your repositories contain an explicit license. Without a license, others cannot legally use or contribute to your open-source work."
        })

    # 5. Project Freshness & Maintenance
    if public_repos > 0 and (pct_recent_up < 35 or recent_updated_repos <= 1):
        recs.append({
            "category": "Activity",
            "priority": "High",
            "title": "Update or archive inactive repositories",
            "description": f"Only {pct_recent_up:.0f}% of your repositories were updated in the last 4 months. Regularly push maintenance commits or archive outdated repositories to keep your portfolio fresh."
        })

    # 6. Repository README coverage
    if public_repos > 0 and pct_readme < 70 and len(recs) < 5:
        recs.append({
            "category": "Documentation",
            "priority": "Medium",
            "title": "Add comprehensive READMEs with demos & setup guides",
            "description": "Ensure your key projects have rich READMEs with screenshots, architecture diagrams, installation instructions, and live demo links."
        })

    # 7. Language diversity & project showcase
    if public_repos > 0 and num_languages <= 1 and len(recs) < 5:
        recs.append({
            "category": "Projects",
            "priority": "Low",
            "title": "Diversify technical portfolio and toolchains",
            "description": "Your public repositories currently showcase 1 primary language. Demonstrating versatility across frontend, backend, or tooling expands your developer profile depth."
        })

    # 8. High impact maintenance / Star pinning
    if total_stars < 5 and public_repos >= 3 and len(recs) < 5:
        recs.append({
            "category": "Community",
            "priority": "Low",
            "title": "Pin your top 3-6 flagship repositories",
            "description": "Customize your pinned repositories on GitHub to highlight your cleanest, best-documented, and most representative work at the top of your profile."
        })

    # Fallback if profile is already top tier
    if len(recs) < 3:
        recs.append({
            "category": "Community",
            "priority": "Low",
            "title": "Contribute to established open-source ecosystems",
            "description": "Engage with upstream repositories through pull requests, code reviews, and issue triage to expand community influence."
        })

    return recs[:5]
