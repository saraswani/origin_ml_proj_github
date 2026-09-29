export interface ProfileInfo {
  name: string;
  avatar_url: string;
  bio: string;
  html_url: string;
  location: string;
  company: string;
  blog: string;
  created_at: string;
  has_profile_readme: boolean;
}

export interface ModelMetadata {
  model_name: string;
  note: string;
}

export interface FeatureMetrics {
  repositories: number;
  followers: number;
  following: number;
  stars: number;
  forks: number;
  languages: number;
  recent_activity: number;
  profile_completeness: number;
  repo_license_presence: number;
  repo_description_completeness: number;
}

export interface ScoreBreakdown {
  profile: number;
  activity: number;
  projects: number;
  community: number;
}

export interface OverviewMetrics {
  repositories: number;
  followers: number;
  following: number;
  stars: number;
  forks: number;
  languages: number;
  account_age_days: number;
  languages_list: string[];
}

export interface TopRepository {
  name: string;
  full_name: string;
  description: string;
  stars: number;
  forks: number;
  language: string;
  license: string | null;
  html_url: string;
  updated_at: string;
  days_since_push: number;
  quality_score: number;
}

export interface Recommendation {
  category: string;
  priority: 'High' | 'Medium' | 'Low';
  title: string;
  description: string;
}

export interface AnalysisResult {
  username: string;
  profile: ProfileInfo;
  score: number;
  grade: string;
  verdict: string;
  model_metadata: ModelMetadata;
  features: FeatureMetrics;
  breakdown: ScoreBreakdown;
  overview: OverviewMetrics;
  top_repositories: TopRepository[];
  recommendations: Recommendation[];
}

export type LoadingStage = 
  | 'idle'
  | 'fetching_profile'
  | 'analyzing_repos'
  | 'calculating_signals'
  | 'generating_score'
  | 'complete'
  | 'error';
