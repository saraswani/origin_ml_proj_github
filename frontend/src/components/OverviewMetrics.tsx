import React from 'react';
import { FolderGit, Users, Star, GitFork, Code2, Clock } from 'lucide-react';
import type { OverviewMetrics as OverviewType } from '../types';

interface OverviewMetricsProps {
  overview: OverviewType;
}

export const OverviewMetrics: React.FC<OverviewMetricsProps> = ({ overview }) => {
  const formatNumber = (num: number) => {
    return new Intl.NumberFormat().format(num);
  };

  const formatAge = (days: number) => {
    const years = (days / 365.25).toFixed(1);
    return `${years} yrs (${days}d)`;
  };

  const metrics = [
    {
      label: 'Repositories',
      value: formatNumber(overview.repositories),
      icon: FolderGit,
    },
    {
      label: 'Followers',
      value: formatNumber(overview.followers),
      icon: Users,
    },
    {
      label: 'Stars Received',
      value: formatNumber(overview.stars),
      icon: Star,
    },
    {
      label: 'Forks Received',
      value: formatNumber(overview.forks),
      icon: GitFork,
    },
    {
      label: 'Languages',
      value: `${overview.languages} Stacks`,
      icon: Code2,
    },
    {
      label: 'Account Age',
      value: formatAge(overview.account_age_days),
      icon: Clock,
    },
  ];

  return (
    <div className="w-full mb-8">
      <h2 className="text-base font-semibold text-white tracking-tight font-sans mb-4">
        GitHub Overview
      </h2>

      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
        {metrics.map((m) => {
          const Icon = m.icon;
          return (
            <div
              key={m.label}
              className="p-4 rounded-2xl bg-gradient-to-b from-neutral-900/60 to-neutral-900/30 border border-neutral-800/80 flex flex-col justify-between hover:border-neutral-700/80 transition-all shadow-sm"
            >
              <div className="flex items-center justify-between text-neutral-500 mb-2">
                <span className="text-[11px] font-mono">{m.label}</span>
                <Icon className="w-3.5 h-3.5 text-neutral-400" />
              </div>
              <div className="text-lg font-bold font-mono text-white truncate">
                {m.value}
              </div>
            </div>
          );
        })}
      </div>

      {overview.languages_list && overview.languages_list.length > 0 && (
        <div className="mt-3 flex items-center gap-1.5 flex-wrap text-xs text-neutral-400 font-mono">
          <span className="text-neutral-500">Detected languages:</span>
          {overview.languages_list.map((lang) => (
            <span
              key={lang}
              className="px-2 py-0.5 rounded bg-neutral-900 border border-neutral-800 text-neutral-300"
            >
              {lang}
            </span>
          ))}
        </div>
      )}
    </div>
  );
};
