import React from 'react';
import { User, Activity, FolderGit2, Users } from 'lucide-react';
import type { ScoreBreakdown as BreakdownType } from '../types';

interface ScoreBreakdownProps {
  breakdown: BreakdownType;
}

export const ScoreBreakdown: React.FC<ScoreBreakdownProps> = ({ breakdown }) => {
  const categories = [
    {
      id: 'profile',
      title: 'Profile',
      score: breakdown.profile,
      icon: User,
      explanation: 'Evaluates profile README, bio completeness, social identity credentials, and follower ratio.',
      color: 'bg-indigo-500',
    },
    {
      id: 'activity',
      title: 'Activity',
      score: breakdown.activity,
      icon: Activity,
      explanation: 'Measures recent repository push frequency, maintenance velocity, and public event signals.',
      color: 'bg-emerald-500',
    },
    {
      id: 'projects',
      title: 'Projects',
      score: breakdown.projects,
      icon: FolderGit2,
      explanation: 'Assesses repository documentation completeness, open-source licenses, and language breadth.',
      color: 'bg-sky-500',
    },
    {
      id: 'community',
      title: 'Community',
      score: breakdown.community,
      icon: Users,
      explanation: 'Reflects public recognition and reach through total repository stars, forks, and followers.',
      color: 'bg-purple-500',
    },
  ];

  return (
    <div className="w-full mb-8">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-base font-semibold text-white tracking-tight font-sans">
          Score Breakdown
        </h2>
        <span className="text-xs font-mono text-neutral-500">4 Core Dimensions (0–100)</span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {categories.map((cat) => {
          const Icon = cat.icon;
          return (
            <div
              key={cat.id}
              className="p-5 rounded-2xl bg-gradient-to-b from-neutral-900/60 to-neutral-900/30 border border-neutral-800/80 flex flex-col justify-between hover:border-neutral-700/80 hover:shadow-lg transition-all"
            >
              <div>
                <div className="flex items-center justify-between mb-3">
                  <div className="flex items-center gap-2">
                    <div className="w-7 h-7 rounded-md bg-neutral-800 flex items-center justify-center text-neutral-300">
                      <Icon className="w-3.5 h-3.5" />
                    </div>
                    <span className="text-sm font-medium text-white">{cat.title}</span>
                  </div>
                  <span className="text-sm font-bold font-mono text-white">
                    {cat.score} <span className="text-xs font-normal text-neutral-500">/ 100</span>
                  </span>
                </div>

                {/* Progress bar */}
                <div className="w-full bg-neutral-800 rounded-full h-2 mb-3 overflow-hidden">
                  <div
                    className={`h-2 rounded-full transition-all duration-700 ${cat.color}`}
                    style={{ width: `${cat.score}%` }}
                  ></div>
                </div>
              </div>

              <p className="text-xs text-neutral-400 leading-relaxed">
                {cat.explanation}
              </p>
            </div>
          );
        })}
      </div>
    </div>
  );
};
