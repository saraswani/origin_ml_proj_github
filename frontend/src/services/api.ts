import type { AnalysisResult } from '../types';

export class ApiError extends Error {
  statusCode: number;
  constructor(message: string, statusCode: number = 500) {
    super(message);
    this.name = 'ApiError';
    this.statusCode = statusCode;
  }
}

export function cleanUsername(input: string): string {
  let cleaned = input.trim();
  // Strip protocols
  cleaned = cleaned.replace(/^https?:\/\//i, '');
  // Strip www. or github.com/
  cleaned = cleaned.replace(/^(?:www\.)?github\.com\//i, '');
  // Strip leading @, trailing slashes, or query params
  cleaned = cleaned.split('?')[0].replace(/^@+/, '').replace(/\/+$/, '');
  return cleaned.trim();
}

export async function analyzeGitHubProfile(
  username: string,
  onProgress?: (stage: string) => void
): Promise<AnalysisResult> {
  const clean = cleanUsername(username);
  if (!clean) {
    throw new ApiError('Please enter a valid GitHub username.', 400);
  }

  onProgress?.('Fetching profile...');

  try {
    const progressTimer = setTimeout(() => {
      onProgress?.('Analyzing repositories...');
    }, 400);

    const progressTimer2 = setTimeout(() => {
      onProgress?.('Calculating profile signals...');
    }, 850);

    const progressTimer3 = setTimeout(() => {
      onProgress?.('Generating score...');
    }, 1300);

    const API_BASE = (import.meta.env.VITE_API_BASE_URL || '').replace(/\/$/, '') + '/api';

    const response = await fetch(`${API_BASE}/analyze`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ username: clean }),
    });


    clearTimeout(progressTimer);
    clearTimeout(progressTimer2);
    clearTimeout(progressTimer3);

    if (!response.ok) {
      let errorDetail = 'Failed to analyze GitHub profile.';
      try {
        const errorJson = await response.json();
        errorDetail = errorJson.detail || errorDetail;
      } catch {
        if (response.status === 404) {
          errorDetail = `GitHub profile '@${clean}' not found.`;
        } else if (response.status === 429) {
          errorDetail = 'GitHub API limit reached. Please try again later.';
        } else if (response.status >= 500) {
          errorDetail = 'Server error occurred while analyzing profile. Please try again.';
        }
      }
      throw new ApiError(errorDetail, response.status);
    }

    const data: AnalysisResult = await response.json();
    return data;
  } catch (err: unknown) {
    if (err instanceof ApiError) {
      throw err;
    }
    const message = err instanceof Error ? err.message : 'Network error or backend unavailable.';
    throw new ApiError(message, 503);
  }
}
