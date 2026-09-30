import React from 'react';
import { Star, GitFork, Scale, Calendar, ExternalLink } from 'lucide-react';
import type { TopRepository } from '../types';

interface RepositoryHighlightsProps {
  repositories: TopRepository[];
}

export const RepositoryHighlights: React.FC<RepositoryHighlightsProps> = ({ repositories }) => {
  if (!repositories || repositories.length === 0) {
    return null;
  }

  const formatRelativeDate = (dateStr: string) => {
    if (!dateStr) return 'Recently';
    try {
      const date = new Date(dateStr);
      const now = new Date();
      const diffDays = Math.floor((now.getTime() - date.getTime()) / (1000 * 3600 * 24));
      if (diffDays <= 0) return 'Today';
      if (diffDays === 1) return 'Yesterday';
      if (diffDays < 30) return `${diffDays}d ago`;
      if (diffDays < 365) return `${Math.floor(diffDays / 30)}mo ago`;
      return `${Math.floor(diffDays / 365)}y ago`;
    } catch {
      return 'Recently';
    }
  };

  return (
    <div className="w-full mb-8">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h2 className="text-base font-semibold text-white tracking-tight font-sans">
            Repository Highlights
          </h2>
          <p className="text-xs text-neutral-400">
            Top public projects ranked by documentation, freshness, licenses, and community signals
          </p>
        </div>
        <span className="text-xs font-mono text-neutral-500">{repositories.length} Flagship Repos</span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {repositories.map((repo) => (
          <a
            key={repo.name}
            href={repo.html_url}
            target="_blank"
            rel="noopener noreferrer"
            className="group p-5 rounded-2xl bg-gradient-to-b from-neutral-900/60 to-neutral-900/30 border border-neutral-800/80 hover:border-neutral-700 hover:bg-neutral-900/80 hover:shadow-lg transition-all flex flex-col justify-between"
          >
            <div>
              <div className="flex items-start justify-between gap-2 mb-2">
                <h3 className="text-sm font-semibold text-white group-hover:text-emerald-400 transition-colors truncate font-mono">
                  {repo.name}
                </h3>
                <ExternalLink className="w-3.5 h-3.5 text-neutral-600 group-hover:text-neutral-400 shrink-0 transition-colors" />
              </div>

              <p className="text-xs text-neutral-400 line-clamp-2 leading-relaxed mb-4 min-h-[32px]">
                {repo.description || 'No description provided.'}
              </p>
            </div>

            <div className="pt-3 border-t border-neutral-800/80 space-y-2 text-xs font-mono">
              <div className="flex items-center justify-between text-neutral-400">
                <div className="flex items-center gap-3">
                  <span className="flex items-center gap-1 text-amber-300">
                    <Star className="w-3 h-3 fill-current" />
                    {repo.stars}
                  </span>
                  <span className="flex items-center gap-1">
                    <GitFork className="w-3 h-3 text-neutral-500" />
                    {repo.forks}
                  </span>
                </div>

                <span className="px-2 py-0.5 rounded bg-neutral-800/80 text-neutral-300 text-[11px]">
                  {repo.language}
                </span>
              </div>

              <div className="flex items-center justify-between text-[11px] text-neutral-500">
                <span className="flex items-center gap-1">
                  <Calendar className="w-3 h-3" />
                  {formatRelativeDate(repo.updated_at)}
                </span>
                
                {repo.license ? (
                  <span className="flex items-center gap-1 text-emerald-400/90">
                    <Scale className="w-3 h-3" />
                    {repo.license}
                  </span>
                ) : (
                  <span className="text-neutral-600">No License</span>
                )}
              </div>
            </div>
          </a>
        ))}
      </div>
    </div>
  );
};
