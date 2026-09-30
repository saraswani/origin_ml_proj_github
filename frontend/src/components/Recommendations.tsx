import React from 'react';
import { Lightbulb } from 'lucide-react';
import type { Recommendation } from '../types';

interface RecommendationsProps {
  recommendations: Recommendation[];
}

export const Recommendations: React.FC<RecommendationsProps> = ({ recommendations }) => {
  if (!recommendations || recommendations.length === 0) {
    return null;
  }

  const getPriorityBadge = (priority: string) => {
    switch (priority.toLowerCase()) {
      case 'high':
        return (
          <span className="inline-flex items-center gap-1 text-[11px] font-mono px-2 py-0.5 rounded bg-rose-950/50 text-rose-300 border border-rose-800/40">
            High Impact
          </span>
        );
      case 'medium':
        return (
          <span className="inline-flex items-center gap-1 text-[11px] font-mono px-2 py-0.5 rounded bg-amber-950/50 text-amber-300 border border-amber-800/40">
            Recommended
          </span>
        );
      default:
        return (
          <span className="inline-flex items-center gap-1 text-[11px] font-mono px-2 py-0.5 rounded bg-neutral-800 text-neutral-400 border border-neutral-700">
            Optimization
          </span>
        );
    }
  };

  return (
    <div className="w-full mb-8">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h2 className="text-base font-semibold text-white tracking-tight font-sans">
            Improve Your GitHub Profile
          </h2>
          <p className="text-xs text-neutral-400">
            Data-backed action items tailored to your specific repository and profile signals
          </p>
        </div>
        <span className="text-xs font-mono text-neutral-500">{recommendations.length} Action Items</span>
      </div>

      <div className="space-y-3">
        {recommendations.map((rec, index) => (
          <div
            key={index}
            className="p-4 sm:p-5 rounded-2xl bg-gradient-to-b from-neutral-900/60 to-neutral-900/30 border border-neutral-800/80 hover:border-neutral-700 transition-all flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 shadow-sm"
          >
            <div className="flex items-start gap-3.5 flex-1">
              <div className="w-7 h-7 rounded-lg bg-neutral-800 border border-neutral-700 flex items-center justify-center text-emerald-400 shrink-0 mt-0.5">
                <Lightbulb className="w-4 h-4" />
              </div>
              <div>
                <div className="flex items-center gap-2.5 flex-wrap mb-1">
                  <h3 className="text-sm font-medium text-white">
                    {rec.title}
                  </h3>
                  {getPriorityBadge(rec.priority)}
                  <span className="text-[11px] font-mono text-neutral-500">
                    [{rec.category}]
                  </span>
                </div>
                <p className="text-xs text-neutral-300 leading-relaxed max-w-2xl">
                  {rec.description}
                </p>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
