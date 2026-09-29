# GitScore 🎯

> **Know how strong your GitHub profile really is.**  
> An objective, production-grade developer profile analyzer powered by a trained **Random Forest Regression** machine learning model and public GitHub metadata.

---

## ⚡ ML Honesty & Methodology Statement

> [!IMPORTANT]
> **Score is an experimental benchmark based on public GitHub activity and profile signals. It is not a measure of programming ability, developer intelligence, or hiring fitness.**

GitScore does not pretend that machine learning magically measures real-world coding capability or engineering skill. Instead, it evaluates public developer portfolio hygiene, repository maintenance velocity, documentation completeness, and community reach signals.

---

## 🚀 Key Features

- **Genuine ML Model (Zero LLM Scoring):** Evaluates profile strength using a trained **Random Forest Regressor** (100 Decision Trees with Variance Reduction MSE splits).
- **19 Extracted Engineering Features:** Analyzes repository hygiene, language diversity, README/bio completeness, open-source license adoption, commit freshness, and event activity.
- **4 Understandable Sub-Dimensions:**
  - **Profile:** Identity completeness, bio, profile README, follower ratios.
  - **Activity:** Commit recency, maintenance frequency, active event signals.
  - **Projects:** Documentation coverage, open-source licenses, language versatility.
  - **Community:** Public star and fork impact, follower reach.
- **Data-Driven Improvement Action Items:** 3–5 tailored recommendations dynamically derived from computed metrics (e.g. missing licenses, lack of descriptions, stale repositories).
- **Zero Login / Zero Private Data:** Only public GitHub REST API data is requested. No passwords, OAuth scopes, or private repositories are ever accessed.
- **Modern Minimalist UI:** Designed with a clean, serious developer tool aesthetic inspired by Linear, Vercel, and Raycast.

---

## 🏗️ Architecture & Project Structure

```text
gitscore/
│
├── frontend/                     # React 18 + TypeScript + Vite + Tailwind CSS
│   ├── src/
│   │   ├── components/           # Reusable UI components
│   │   │   ├── Navbar.tsx
│   │   │   ├── LandingHero.tsx
│   │   │   ├── LoadingProgress.tsx
│   │   │   ├── ScoreSection.tsx
│   │   │   ├── ScoreBreakdown.tsx
│   │   │   ├── OverviewMetrics.tsx
│   │   │   ├── RepositoryHighlights.tsx
│   │   │   ├── Recommendations.tsx
│   │   │   ├── ModelTransparency.tsx
│   │   │   └── ErrorBanner.tsx
│   │   ├── services/
│   │   │   └── api.ts            # Client API service with progressive stage updates
│   │   ├── types/
│   │   │   └── index.ts          # TypeScript interfaces
│   │   ├── App.tsx               # Main application orchestration
│   │   └── index.css             # Tailwind design system & styling
│   ├── vite.config.ts
│   └── package.json
│
├── backend/                      # Python + FastAPI backend
│   ├── main.py                   # FastAPI REST API endpoints
│   ├── github_service.py         # Async GitHub REST client with in-memory caching & rate-limit handling
│   ├── feature_engineering.py    # 19-feature extractor & repo quality scoring
│   ├── predictor.py              # ML score inference, grade classification & verdict engine
│   ├── recommendations.py        # Data-driven recommendation rule system
│   ├── test_backend.py           # Standalone integration test suite
│   └── models/
│       ├── model.pkl             # Serialized trained Random Forest Regressor
│       └── model_metadata.json   # Model evaluation metrics & feature weights
│
├── ml/                           # ML Training & Evaluation Pipeline
│   ├── model.py                  # Random Forest Regressor & Decision Tree implementation
│   ├── generate_dataset.py       # Synthetic dataset generator based on realistic developer archetypes
│   ├── train.py                  # Model training and artifact serialization script
│   ├── evaluate.py               # Evaluation script (MAE, RMSE, R², Feature Importances)
│   ├── dataset.csv               # 4,000-sample training dataset
│   └── model.pkl                 # Model backup checkpoint
│
├── .env.example                  # Environment variable configuration template
└── README.md
```

---

## 🧠 Machine Learning Design

### Why Random Forest Regression?

1. **Non-Linear Relationships:** Tabular developer metrics (e.g. stars, account age, repository counts) have diminishing returns and non-linear interactions that linear regression cannot capture.
2. **Robustness to Extreme Outliers:** High-profile accounts (e.g. Linus Torvalds with 200k+ followers) do not break tree splits or skew predictions for typical developers.
3. **Interpretability & Feature Importance:** Tree ensembles allow calculating exact Mean Squared Error variance reductions to see which profile signals influence the score most.
4. **Deterministic & Fast:** Zero hallucination, sub-millisecond inference time, and 100% reproducible results.

### Feature Importance Rankings (from `ml/evaluate.py`)

| Rank | Feature Name | Description | Importance |
|:---:|:---|:---|:---:|
| 1 | `repo_license_presence` | Percentage of repositories with open-source licenses | **13.29%** |
| 2 | `activity_proxy_score` | Recent public commit & push activity velocity | **13.19%** |
| 3 | `repo_description_completeness` | Percentage of repositories with clear descriptions | **11.10%** |
| 4 | `total_stars` | Cumulative stargazers received across all public repositories | **10.58%** |
| 5 | `profile_completeness` | Presence of bio, location, company, website, avatar, socials | **10.23%** |
| 6 | `pct_repos_with_readme` | Documentation coverage across projects | **8.90%** |
| 7 | `account_age_days` | Age of GitHub profile in days | **8.57%** |
| 8 | `public_repos` | Total number of public repositories | **6.07%** |
| 9 | `num_languages` | Number of distinct programming languages used | **3.68%** |
| 10 | `followers` | Follower count (community signal) | **3.28%** |
| 11 | `total_forks` | Public project forks received | **3.05%** |
| 12 | `recent_updated_repos` | Repositories updated within the last 120 days | **2.86%** |
| 13 | `active_repos` | Repositories with active pushes or community engagement | **2.41%** |
| 14-19 | `avg_stars`, `avg_forks`, `following`, `pct_recent_updated`, `has_profile_readme`, `has_bio` | Synergy & fine-grained tuning signals | **< 2.0%** |

### Model Performance Metrics

- **Total Dataset:** 4,000 samples across 5 developer archetypes (Beginner, Junior Learner, Regular Developer, Experienced Maintainer, Top-Tier Creator)
- **Train MAE:** 1.23 points
- **Test MAE:** 2.01 points
- **Test RMSE:** 2.51 points
- **Test R² (Variance Explained):** **0.9893**

---

## 🛠️ Quickstart Guide

### Prerequisites

- **Python 3.10+**
- **Node.js 18+** & **npm**

---

### Step 1. ML Model Setup (Optional, pre-trained model included)

To regenerate the dataset and train the model from scratch:

```bash
# 1. Generate realistic dataset
python ml/generate_dataset.py

# 2. Train Random Forest model and save model.pkl
python ml/train.py

# 3. Evaluate model metrics and feature importances
python ml/evaluate.py
```

---

### Step 2. Backend Setup & Startup

1. Install Python dependencies:

```bash
pip install fastapi uvicorn numpy python-dotenv httpx
```

2. (Optional) Set up environment variables in `.env`:

```bash
cp .env.example .env
```

*Note: You can add `GITHUB_TOKEN=your_token_here` in `.env` to increase the GitHub API rate limit from 60 to 5,000 requests/hour.*

3. Run the FastAPI server:

```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

The backend will be live at `http://127.0.0.1:8000`.  
Interactive Swagger docs: `http://127.0.0.1:8000/docs`.

---

### Step 3. Frontend Setup & Startup

1. Navigate to the `frontend` directory:

```bash
cd frontend
```

2. Install dependencies:

```bash
npm install
```

3. Start the development server:

```bash
npm run dev
```

Open `http://localhost:5173` in your browser.

---

## 📡 API Reference

### `GET /api/health`
Returns backend health and model status.

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "model_loaded": true
}
```

### `POST /api/analyze`
Analyzes a GitHub username and returns score, grade, breakdown, overview, repository highlights, and recommendations.

**Request Body:**
```json
{
  "username": "octocat"
}
```

**Response:**
```json
{
  "username": "octocat",
  "profile": {
    "name": "The Octocat",
    "avatar_url": "https://avatars.githubusercontent.com/u/583231?v=4",
    "bio": "",
    "html_url": "https://github.com/octocat",
    "location": "San Francisco",
    "company": "@github",
    "blog": "https://github.blog",
    "created_at": "2011-01-25T18:44:36Z",
    "has_profile_readme": false
  },
  "score": 78,
  "grade": "Strong",
  "verdict": "Your profile has solid project and activity signals, with room to improve documentation and consistency.",
  "features": {
    "repositories": 8,
    "followers": 24329,
    "following": 9,
    "stars": 22238,
    "forks": 167989,
    "languages": 3,
    "recent_activity": 45,
    "profile_completeness": 62.5,
    "repo_license_presence": 25.0,
    "repo_description_completeness": 75.0
  },
  "breakdown": {
    "profile": 55,
    "activity": 45,
    "projects": 68,
    "community": 100
  },
  "overview": {
    "repositories": 8,
    "followers": 24329,
    "following": 9,
    "stars": 22238,
    "forks": 167989,
    "languages": 3,
    "account_age_days": 5725,
    "languages_list": ["CSS", "HTML", "Ruby"]
  },
  "top_repositories": [
    {
      "name": "Spoon-Knife",
      "full_name": "octocat/Spoon-Knife",
      "description": "This repo is for demonstration purposes only.",
      "stars": 14200,
      "forks": 149000,
      "language": "HTML",
      "license": "MIT",
      "html_url": "https://github.com/octocat/Spoon-Knife",
      "updated_at": "2024-01-15T12:00:00Z",
      "days_since_push": 20,
      "quality_score": 82.5
    }
  ],
  "recommendations": [
    {
      "category": "Profile",
      "priority": "High",
      "title": "Add a special Profile README",
      "description": "Create a repository matching your username to introduce yourself and showcase featured projects."
    },
    {
      "category": "Projects",
      "priority": "Medium",
      "title": "Include open-source licenses",
      "description": "Only 25% of your repositories contain an explicit license."
    }
  ]
}
```

---

## 🔒 Security & Privacy

- **No Secrets in Frontend:** All GitHub API calls and optional credentials stay strictly on the backend.
- **In-Memory TTL Caching:** Protects against rate exhaustion by caching responses for 15 minutes.
- **Sanitized Input:** Username regex validation prevents injection and malformed requests.
- **Zero Tracking:** No personal data is recorded or stored in external databases.

---

## 📄 License

MIT License — open for personal use, learning, and customization.
