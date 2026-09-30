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
    <div className="relative w-full max-w-4xl mx-auto px-4 py-12 sm:py-20 text-center">
      {/* Ambient gradient glow in hero background */}
      <div className="pointer-events-none absolute -top-24 left-1/2 -translate-x-1/2 w-72 sm:w-[500px] h-72 sm:h-[500px] bg-gradient-to-tr from-emerald-500/10 via-cyan-500/10 to-indigo-500/10 blur-3xl rounded-full -z-10" />

      {/* Badge */}
      <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-neutral-900/90 border border-neutral-800 text-neutral-300 text-xs font-mono mb-6 sm:mb-8 backdrop-blur-md shadow-sm">
        <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
        <span className="truncate">Scikit-Learn Random Forest Regression</span>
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
      <div className="max-w-xl mx-auto mb-5">
        <form onSubmit={handleSubmit} className="relative flex flex-col sm:flex-row gap-2.5 sm:gap-2">
          <div className="relative flex-1">
            <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-neutral-500 font-mono text-xs sm:text-sm">
              github.com/
            </div>
            <input
              type="text"
              value={username}
              onChange={handleInputChange}
              placeholder="username"
              disabled={isLoading}
              className="w-full pl-24 sm:pl-28 pr-4 py-3.5 bg-neutral-900/90 border border-neutral-700/80 focus:border-emerald-500 rounded-xl text-white font-mono text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500/20 transition-all placeholder:text-neutral-600 disabled:opacity-50 shadow-inner"
              autoFocus
            />
          </div>
          <button
            type="submit"
            disabled={isLoading || !username.trim()}
            className="w-full sm:w-auto px-6 py-3.5 bg-white hover:bg-neutral-200 active:scale-[0.98] text-neutral-950 font-semibold text-sm rounded-xl flex items-center justify-center gap-2 transition-all disabled:opacity-40 disabled:cursor-not-allowed shadow-md font-sans shrink-0 cursor-pointer"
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
      <div className="flex flex-col sm:flex-row items-center justify-center gap-2.5 sm:gap-3 text-xs text-neutral-500 mb-12 sm:mb-16 font-mono">
        <span className="text-neutral-500">Try popular profiles:</span>
        <div className="flex items-center gap-1.5 flex-wrap justify-center">
          {['octocat', 'torvalds', 'shadcn', 'antirez'].map((user) => (
            <button
              key={user}
              onClick={() => handleSampleClick(user)}
              type="button"
              disabled={isLoading}
              className="px-2.5 py-1 sm:py-0.5 rounded-lg sm:rounded bg-neutral-900/90 hover:bg-neutral-800 hover:text-neutral-200 border border-neutral-800 text-neutral-400 transition-colors cursor-pointer active:scale-95"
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
