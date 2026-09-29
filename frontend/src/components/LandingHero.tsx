import React, { useState } from 'react';
import { UserCheck, FolderGit2, Flame, ArrowRight, ShieldCheck } from 'lucide-react';
import { cleanUsername } from '../services/api';


interface LandingHeroProps {
  onAnalyze: (username: string) => void;
  isLoading: boolean;
}

export const LandingHero: React.FC<LandingHeroProps> = ({ onAnalyze, isLoading }) => {
  const [username, setUsername] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const cleaned = cleanUsername(username);
    if (cleaned && !isLoading) {
      onAnalyze(cleaned);
    }
  };

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const val = e.target.value;
    // If user pastes full URL, auto clean it in the input field
    if (val.includes('github.com/') || val.startsWith('http://') || val.startsWith('https://')) {
      setUsername(cleanUsername(val));
    } else {
      setUsername(val.replace(/^@+/, ''));
    }
  };

  const handleSampleClick = (sampleUser: string) => {
    setUsername(sampleUser);
    onAnalyze(sampleUser);
  };


  return (
    <div className="w-full max-w-4xl mx-auto px-4 py-16 sm:py-24 text-center">
      {/* Badge */}
      <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-neutral-900 border border-neutral-800 text-neutral-300 text-xs font-mono mb-8">
        <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
        <span>Scikit-Learn Random Forest Regression</span>
      </div>

      {/* Hero Title */}
      <h1 className="text-4xl sm:text-6xl font-bold tracking-tight text-white mb-4">
        Know how strong your <br className="hidden sm:inline" />
        <span className="text-transparent bg-clip-text bg-gradient-to-r from-neutral-100 via-neutral-300 to-neutral-500">
          GitHub profile really is.
        </span>
      </h1>

      {/* Subtitle */}
      <p className="text-base sm:text-lg text-neutral-400 max-w-2xl mx-auto mb-10 leading-relaxed font-normal">
        Analyze your public GitHub activity, projects, profile completeness and community signals with an objective ML model.
      </p>

      {/* Form Input */}
      <div className="max-w-xl mx-auto mb-4">
        <form onSubmit={handleSubmit} className="relative flex flex-col sm:flex-row gap-2">
          <div className="relative flex-1">
            <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-neutral-500 font-mono text-sm">
              github.com/
            </div>
            <input
              type="text"
              value={username}
              onChange={handleInputChange}
              placeholder="username"
              disabled={isLoading}
              className="w-full pl-28 pr-4 py-3.5 bg-neutral-900/90 border border-neutral-700 focus:border-emerald-500 rounded-xl text-white font-mono text-sm focus:outline-none focus:ring-1 focus:ring-emerald-500/50 transition-all placeholder:text-neutral-600 disabled:opacity-50"
              autoFocus
            />

          </div>
          <button
            type="submit"
            disabled={isLoading || !username.trim()}
            className="px-6 py-3.5 bg-white hover:bg-neutral-200 text-neutral-950 font-medium text-sm rounded-xl flex items-center justify-center gap-2 transition-all disabled:opacity-40 disabled:cursor-not-allowed shadow-sm font-sans shrink-0 cursor-pointer"
          >
            {isLoading ? (
              <span className="flex items-center gap-2">
                <span className="w-4 h-4 border-2 border-neutral-900 border-t-transparent rounded-full animate-spin"></span>
                Analyzing...
              </span>
            ) : (
              <>
                <span>Analyze Profile</span>
                <ArrowRight className="w-4 h-4" />
              </>
            )}
          </button>
        </form>
      </div>

      {/* Sample user suggestions & public notice */}
      <div className="flex flex-col sm:flex-row items-center justify-center gap-3 text-xs text-neutral-500 mb-16 font-mono">
        <span className="text-neutral-500">Try popular profiles:</span>
        <div className="flex items-center gap-1.5 flex-wrap justify-center">
          {['octocat', 'torvalds', 'shadcn', 'antirez'].map((user) => (
            <button
              key={user}
              onClick={() => handleSampleClick(user)}
              type="button"
              disabled={isLoading}
              className="px-2 py-0.5 rounded bg-neutral-900 hover:bg-neutral-800 hover:text-neutral-300 border border-neutral-800 text-neutral-400 transition-colors cursor-pointer"
            >
              @{user}
            </button>
          ))}
        </div>
      </div>

      <div className="text-xs text-neutral-500 mb-16">
        <span>Only public GitHub data is analyzed. No login or token required.</span>
      </div>

      {/* Three Benefit Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-left max-w-4xl mx-auto pt-6 border-t border-neutral-800/80">
        <div className="p-5 rounded-xl bg-neutral-900/40 border border-neutral-800 hover:border-neutral-700 transition-colors">
          <div className="w-9 h-9 rounded-lg bg-neutral-900 border border-neutral-800 flex items-center justify-center text-neutral-300 mb-4">
            <UserCheck className="w-4 h-4" />
          </div>
          <h2 className="text-sm font-semibold text-white mb-1.5 font-sans">Profile</h2>
          <p className="text-xs text-neutral-400 leading-relaxed">
            Understand how complete your developer profile is, from README and bio to social credentials.
          </p>
        </div>

        <div className="p-5 rounded-xl bg-neutral-900/40 border border-neutral-800 hover:border-neutral-700 transition-colors">
          <div className="w-9 h-9 rounded-lg bg-neutral-900 border border-neutral-800 flex items-center justify-center text-neutral-300 mb-4">
            <FolderGit2 className="w-4 h-4" />
          </div>
          <h2 className="text-sm font-semibold text-white mb-1.5 font-sans">Projects</h2>
          <p className="text-xs text-neutral-400 leading-relaxed">
            See how strong and active your repositories look, factoring in descriptions, licenses, and stack diversity.
          </p>
        </div>

        <div className="p-5 rounded-xl bg-neutral-900/40 border border-neutral-800 hover:border-neutral-700 transition-colors">
          <div className="w-9 h-9 rounded-lg bg-neutral-900 border border-neutral-800 flex items-center justify-center text-neutral-300 mb-4">
            <Flame className="w-4 h-4 text-emerald-400" />
          </div>
          <h2 className="text-sm font-semibold text-white mb-1.5 font-sans">Activity</h2>
          <p className="text-xs text-neutral-400 leading-relaxed">
            Identify areas where your GitHub presence can improve through recent commits, maintenance, and event velocity.
          </p>
        </div>
      </div>
    </div>
  );
};
