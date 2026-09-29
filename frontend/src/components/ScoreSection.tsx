import React from 'react';
import { ExternalLink, MapPin, Building, Info, FileCode2 } from 'lucide-react';
import type { AnalysisResult } from '../types';

interface ScoreSectionProps {
  data: AnalysisResult;
}

export const ScoreSection: React.FC<ScoreSectionProps> = ({ data }) => {
  const { profile, score, grade, verdict, username } = data;

  const getGradeBadgeColor = (g: string) => {
    switch (g.toLowerCase()) {
      case 'elite':
        return 'bg-purple-950/60 text-purple-300 border-purple-800/60';
      case 'strong':
        return 'bg-emerald-950/60 text-emerald-300 border-emerald-800/60';
      case 'developing':
        return 'bg-blue-950/60 text-blue-300 border-blue-800/60';
      case 'foundational':
        return 'bg-amber-950/60 text-amber-300 border-amber-800/60';
      default:
        return 'bg-neutral-800 text-neutral-300 border-neutral-700';
    }
  };

  const getScoreColor = (s: number) => {
    if (s >= 85) return 'text-purple-400';
    if (s >= 70) return 'text-emerald-400';
    if (s >= 50) return 'text-blue-400';
    if (s >= 30) return 'text-amber-400';
    return 'text-neutral-400';
  };

  return (
    <div className="w-full bg-neutral-900/50 border border-neutral-800 rounded-2xl p-6 sm:p-8 mb-8 backdrop-blur-sm">
      <div className="flex flex-col lg:flex-row items-start lg:items-center justify-between gap-8">
        {/* Left: User Profile Info */}
        <div className="flex items-start gap-4 sm:gap-5 flex-1 min-w-0">
          <img
            src={profile.avatar_url}
            alt={`@${username}`}
            className="w-16 h-16 sm:w-20 sm:h-20 rounded-2xl border border-neutral-700 bg-neutral-800 object-cover shrink-0"
          />
          <div className="min-w-0 flex-1">
            <div className="flex items-center gap-2.5 flex-wrap mb-1">
              <h1 className="text-xl sm:text-2xl font-bold text-white tracking-tight truncate">
                {profile.name || username}
              </h1>
              <span className="text-sm font-mono text-neutral-400">@{username}</span>
              <a
                href={profile.html_url}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1 text-xs text-neutral-500 hover:text-white transition-colors"
                title="View on GitHub"
              >
                <ExternalLink className="w-3.5 h-3.5" />
              </a>
            </div>

            {profile.bio && (
              <p className="text-sm text-neutral-300 mb-3 max-w-xl line-clamp-2 leading-relaxed">
                {profile.bio}
              </p>
            )}

            <div className="flex items-center gap-4 text-xs text-neutral-400 font-mono flex-wrap">
              {profile.location && (
                <span className="flex items-center gap-1">
                  <MapPin className="w-3.5 h-3.5 text-neutral-500" />
                  {profile.location}
                </span>
              )}
              {profile.company && (
                <span className="flex items-center gap-1">
                  <Building className="w-3.5 h-3.5 text-neutral-500" />
                  {profile.company}
                </span>
              )}
              {profile.has_profile_readme && (
                <span className="flex items-center gap-1 text-emerald-400">
                  <FileCode2 className="w-3.5 h-3.5" />
                  Profile README Active
                </span>
              )}
            </div>
          </div>
        </div>

        {/* Right: Big Score Card */}
        <div className="w-full lg:w-auto flex flex-col items-center lg:items-end p-6 rounded-xl bg-neutral-950/70 border border-neutral-800/90 shrink-0 min-w-[240px]">
          <div className="text-[11px] font-mono uppercase tracking-wider text-neutral-500 mb-1">
            GitHub Profile Score
          </div>
          <div className="flex items-baseline gap-2 mb-2">
            <span className={`text-5xl sm:text-6xl font-extrabold tracking-tight ${getScoreColor(score)} font-mono`}>
              {score}
            </span>
            <span className="text-xl font-mono text-neutral-600">/ 100</span>
          </div>

          <div className={`px-3 py-1 rounded-full text-xs font-semibold border ${getGradeBadgeColor(grade)} mb-2 font-mono`}>
            {grade} Rating
          </div>
        </div>
      </div>

      {/* Verdict text */}
      <div className="mt-6 pt-5 border-t border-neutral-800/80 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 text-sm">
        <p className="text-neutral-300 leading-relaxed font-sans flex-1">
          {verdict}
        </p>
      </div>

      {/* Honesty Disclaimer Banner */}
      <div className="mt-4 p-3 rounded-lg bg-neutral-950/60 border border-neutral-800 flex items-start gap-2.5 text-xs text-neutral-400">
        <Info className="w-4 h-4 text-neutral-500 shrink-0 mt-0.5" />
        <span>
          <strong>ML Transparency Note:</strong> Score is an experimental benchmark based on public GitHub activity and profile signals. It is not a measure of programming ability or hiring fitness.
        </span>
      </div>
    </div>
  );
};
