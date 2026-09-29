import os
import csv
import random
import math
import numpy as np

def generate_dataset(num_samples=4000, seed=42, output_path="ml/dataset.csv"):
    random.seed(seed)
    np.random.seed(seed)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    headers = [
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
        "activity_proxy_score",
        "score"
    ]
    
    rows = []
    
    # Archetype distributions:
    # 1. New / Inactive beginner (~20%)
    # 2. Student / Junior learner (~30%)
    # 3. Regular active hobbyist / developer (~30%)
    # 4. Senior / Experienced OSS contributor (~15%)
    # 5. High-profile / Top maintainer (~5%)
    
    for _ in range(num_samples):
        archetype = random.choices(
            ["beginner", "junior", "regular", "experienced", "top_tier"],
            weights=[0.20, 0.30, 0.30, 0.15, 0.05]
        )[0]
        
        if archetype == "beginner":
            account_age_days = random.randint(10, 400)
            public_repos = random.randint(0, 5)
            followers = int(np.random.exponential(scale=2))
            following = random.randint(0, 15)
            total_stars = int(np.random.exponential(scale=1))
            total_forks = int(np.random.exponential(scale=0.5))
            
            recent_updated_repos = random.randint(0, min(public_repos, 2))
            active_repos = random.randint(0, min(public_repos, 2))
            num_languages = random.randint(0, min(public_repos, 2))
            
            has_profile_readme = 1 if random.random() < 0.15 else 0
            has_bio = 1 if random.random() < 0.3 else 0
            profile_completeness = round(random.uniform(10, 45), 1)
            
            if public_repos > 0:
                repo_description_completeness = round(random.uniform(0, 40), 1)
                repo_license_presence = round(random.uniform(0, 20), 1)
                pct_repos_with_readme = round(random.uniform(10, 60), 1)
                pct_recent_updated = round((recent_updated_repos / public_repos) * 100, 1)
                avg_stars_per_repo = round(total_stars / public_repos, 2)
                avg_forks_per_repo = round(total_forks / public_repos, 2)
            else:
                repo_description_completeness = 0.0
                repo_license_presence = 0.0
                pct_repos_with_readme = 0.0
                pct_recent_updated = 0.0
                avg_stars_per_repo = 0.0
                avg_forks_per_repo = 0.0
                
            activity_proxy_score = round(random.uniform(5, 35), 1)

        elif archetype == "junior":
            account_age_days = random.randint(180, 1200)
            public_repos = random.randint(4, 18)
            followers = int(np.random.exponential(scale=8)) + random.randint(1, 10)
            following = random.randint(5, 40)
            total_stars = int(np.random.exponential(scale=6)) + random.randint(0, 10)
            total_forks = int(np.random.exponential(scale=2)) + random.randint(0, 5)
            
            recent_updated_repos = random.randint(1, min(public_repos, 6))
            active_repos = random.randint(1, min(public_repos, 8))
            num_languages = random.randint(1, min(public_repos, 4))
            
            has_profile_readme = 1 if random.random() < 0.55 else 0
            has_bio = 1 if random.random() < 0.70 else 0
            profile_completeness = round(random.uniform(40, 75), 1)
            
            repo_description_completeness = round(random.uniform(30, 80), 1)
            repo_license_presence = round(random.uniform(15, 60), 1)
            pct_repos_with_readme = round(random.uniform(40, 85), 1)
            pct_recent_updated = round((recent_updated_repos / public_repos) * 100, 1)
            avg_stars_per_repo = round(total_stars / public_repos, 2)
            avg_forks_per_repo = round(total_forks / public_repos, 2)
            activity_proxy_score = round(random.uniform(30, 65), 1)

        elif archetype == "regular":
            account_age_days = random.randint(500, 2500)
            public_repos = random.randint(10, 45)
            followers = int(np.random.exponential(scale=25)) + random.randint(10, 50)
            following = random.randint(10, 100)
            total_stars = int(np.random.exponential(scale=40)) + random.randint(15, 80)
            total_forks = int(np.random.exponential(scale=15)) + random.randint(3, 30)
            
            recent_updated_repos = random.randint(3, min(public_repos, 15))
            active_repos = random.randint(4, min(public_repos, 20))
            num_languages = random.randint(3, min(public_repos, 8))
            
            has_profile_readme = 1 if random.random() < 0.75 else 0
            has_bio = 1 if random.random() < 0.85 else 0
            profile_completeness = round(random.uniform(60, 90), 1)
            
            repo_description_completeness = round(random.uniform(60, 95), 1)
            repo_license_presence = round(random.uniform(40, 85), 1)
            pct_repos_with_readme = round(random.uniform(65, 95), 1)
            pct_recent_updated = round((recent_updated_repos / public_repos) * 100, 1)
            avg_stars_per_repo = round(total_stars / public_repos, 2)
            avg_forks_per_repo = round(total_forks / public_repos, 2)
            activity_proxy_score = round(random.uniform(55, 85), 1)

        elif archetype == "experienced":
            account_age_days = random.randint(1200, 4500)
            public_repos = random.randint(25, 100)
            followers = int(np.random.exponential(scale=120)) + random.randint(60, 300)
            following = random.randint(20, 200)
            total_stars = int(np.random.exponential(scale=300)) + random.randint(100, 1000)
            total_forks = int(np.random.exponential(scale=80)) + random.randint(20, 250)
            
            recent_updated_repos = random.randint(6, min(public_repos, 30))
            active_repos = random.randint(10, min(public_repos, 45))
            num_languages = random.randint(4, min(public_repos, 12))
            
            has_profile_readme = 1 if random.random() < 0.88 else 0
            has_bio = 1 if random.random() < 0.95 else 0
            profile_completeness = round(random.uniform(75, 100), 1)
            
            repo_description_completeness = round(random.uniform(75, 100), 1)
            repo_license_presence = round(random.uniform(65, 100), 1)
            pct_repos_with_readme = round(random.uniform(80, 100), 1)
            pct_recent_updated = round((recent_updated_repos / public_repos) * 100, 1)
            avg_stars_per_repo = round(total_stars / public_repos, 2)
            avg_forks_per_repo = round(total_forks / public_repos, 2)
            activity_proxy_score = round(random.uniform(70, 95), 1)

        else: # top_tier
            account_age_days = random.randint(2000, 6000)
            public_repos = random.randint(40, 250)
            followers = int(np.random.exponential(scale=800)) + random.randint(500, 5000)
            following = random.randint(20, 400)
            total_stars = int(np.random.exponential(scale=2500)) + random.randint(1500, 20000)
            total_forks = int(np.random.exponential(scale=600)) + random.randint(300, 4000)
            
            recent_updated_repos = random.randint(12, min(public_repos, 60))
            active_repos = random.randint(20, min(public_repos, 90))
            num_languages = random.randint(6, min(public_repos, 18))
            
            has_profile_readme = 1 if random.random() < 0.95 else 0
            has_bio = 1
            profile_completeness = round(random.uniform(85, 100), 1)
            
            repo_description_completeness = round(random.uniform(85, 100), 1)
            repo_license_presence = round(random.uniform(80, 100), 1)
            pct_repos_with_readme = round(random.uniform(88, 100), 1)
            pct_recent_updated = round((recent_updated_repos / public_repos) * 100, 1)
            avg_stars_per_repo = round(total_stars / public_repos, 2)
            avg_forks_per_repo = round(total_forks / public_repos, 2)
            activity_proxy_score = round(random.uniform(85, 100), 1)

        # Ground truth continuous composite score calculation
        # Sub-dimension 1: Profile Signals (15%)
        s_profile = (
            profile_completeness * 0.50 +
            (has_profile_readme * 25.0) +
            (has_bio * 15.0) +
            min(10.0, (following / 20.0) * 10.0)
        )
        s_profile = min(100.0, max(0.0, s_profile))

        # Sub-dimension 2: Activity Signals (25%)
        # Recency ratio, active repos count, activity proxy
        repo_act_ratio = (recent_updated_repos / max(1, public_repos)) * 100
        s_activity = (
            activity_proxy_score * 0.45 +
            repo_act_ratio * 0.35 +
            min(20.0, active_repos * 2.0)
        )
        s_activity = min(100.0, max(0.0, s_activity))

        # Sub-dimension 3: Projects & Quality Signals (35%)
        # Doc completeness, license presence, readme presence, repo count, languages
        repo_vol_score = min(100.0, (public_repos / 30.0) * 100.0)
        lang_score = min(100.0, (num_languages / 6.0) * 100.0)
        s_projects = (
            pct_repos_with_readme * 0.25 +
            repo_description_completeness * 0.25 +
            repo_license_presence * 0.20 +
            repo_vol_score * 0.15 +
            lang_score * 0.15
        )
        s_projects = min(100.0, max(0.0, s_projects))

        # Sub-dimension 4: Community & Reach Signals (25%)
        # Stars, forks, followers (log scaled for non-linear prestige)
        star_signal = min(100.0, math.log1p(total_stars) / math.log1p(3000) * 100.0)
        fork_signal = min(100.0, math.log1p(total_forks) / math.log1p(600) * 100.0)
        follower_signal = min(100.0, math.log1p(followers) / math.log1p(800) * 100.0)
        s_community = (
            star_signal * 0.45 +
            follower_signal * 0.35 +
            fork_signal * 0.20
        )
        s_community = min(100.0, max(0.0, s_community))

        # Combined composite score with slight age factor and non-linear synergy
        base_score = (
            s_profile * 0.15 +
            s_activity * 0.25 +
            s_projects * 0.35 +
            s_community * 0.25
        )
        
        # Account age stability bonus (up to +5 points for mature accounts > 1 year)
        age_bonus = min(5.0, (account_age_days / 730.0) * 5.0)
        
        # Add slight realistic Gaussian noise
        noise = random.gauss(0, 1.8)
        
        final_score = round(float(np.clip(base_score * 0.95 + age_bonus + noise, 5.0, 99.0)), 1)
        
        rows.append([
            followers,
            following,
            public_repos,
            account_age_days,
            total_stars,
            total_forks,
            avg_stars_per_repo,
            avg_forks_per_repo,
            recent_updated_repos,
            pct_recent_updated,
            active_repos,
            num_languages,
            has_profile_readme,
            has_bio,
            profile_completeness,
            repo_description_completeness,
            repo_license_presence,
            pct_repos_with_readme,
            activity_proxy_score,
            final_score
        ])
        
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
        
    print(f"Generated {len(rows)} samples in {output_path}")

if __name__ == "__main__":
    generate_dataset()
