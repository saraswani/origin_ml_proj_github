import React, { useState } from 'react';
import { Navbar } from './components/Navbar';
import { LandingHero } from './components/LandingHero';
import { LoadingProgress } from './components/LoadingProgress';
import { ScoreSection } from './components/ScoreSection';
import { ScoreBreakdown } from './components/ScoreBreakdown';
import { OverviewMetrics } from './components/OverviewMetrics';
import { RepositoryHighlights } from './components/RepositoryHighlights';
import { Recommendations } from './components/Recommendations';
import { ModelTransparency } from './components/ModelTransparency';
import { ErrorBanner } from './components/ErrorBanner';
import { analyzeGitHubProfile, ApiError, cleanUsername } from './services/api';
import type { AnalysisResult } from './types';
import { Search } from 'lucide-react';

export function App() {
  const [targetUser, setTargetUser] = useState<string>('');
  const [searchInput, setSearchInput] = useState<string>('');
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [loadingStage, setLoadingStage] = useState<string>('Fetching profile...');
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  const handleAnalyze = async (username: string) => {
    const clean = cleanUsername(username);
    if (!clean) return;

    setTargetUser(clean);
    setSearchInput(clean);
    setIsLoading(true);
    setErrorMessage(null);
    setLoadingStage('Fetching profile...');

    try {
      const data = await analyzeGitHubProfile(clean, (stage) => {
        setLoadingStage(stage);
      });
      setResult(data);
    } catch (err: unknown) {
      if (err instanceof ApiError) {
        setErrorMessage(err.message);
      } else {
        setErrorMessage('Failed to connect to GitScore analysis service.');
      }
      setResult(null);
    } finally {
      setIsLoading(false);
    }
  };

  const handleReset = () => {
    setResult(null);
    setErrorMessage(null);
    setIsLoading(false);
    setTargetUser('');
    setSearchInput('');
  };

  const handleInlineSearch = (e: React.FormEvent) => {
    e.preventDefault();
    const clean = cleanUsername(searchInput);
    if (clean) {
      handleAnalyze(clean);
    }
  };


  return (
    <div className="min-h-screen bg-[#0b0f17] text-neutral-100 flex flex-col font-sans">
      <Navbar onReset={handleReset} isAnalyzed={Boolean(result)} />

      <main className="flex-1 w-full max-w-6xl mx-auto px-4 sm:px-6 py-6 flex flex-col">
        {/* Landing Hero View */}
        {!isLoading && !result && !errorMessage && (
          <LandingHero onAnalyze={handleAnalyze} isLoading={isLoading} />
        )}

        {/* Loading Progress State */}
        {isLoading && (
          <LoadingProgress 
            currentStageText={loadingStage} 
            username={targetUser} 
          />
        )}

        {/* Error State */}
        {!isLoading && errorMessage && (
          <ErrorBanner
            message={errorMessage}
            onRetry={() => handleAnalyze(targetUser)}
            onReset={handleReset}
          />
        )}

        {/* Results View */}
        {!isLoading && result && (
          <div className="w-full animate-in fade-in duration-500">
            {/* Quick Re-Analyze Search Bar */}
            <div className="mb-6 flex flex-col md:flex-row items-stretch md:items-center justify-between gap-3 p-3 bg-neutral-900/50 border border-neutral-800/80 rounded-2xl backdrop-blur-md shadow-sm">
              <form onSubmit={handleInlineSearch} className="flex items-center gap-2 w-full md:w-auto flex-1 max-w-md">
                <div className="relative w-full">
                  <span className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none text-neutral-500 font-mono text-xs">
                    github.com/
                  </span>
                  <input
                    type="text"
                    value={searchInput}
                    onChange={(e) => setSearchInput(e.target.value)}
                    placeholder="username"
                    className="w-full pl-24 pr-3 py-2 bg-neutral-950/80 border border-neutral-700/80 rounded-xl text-xs font-mono text-white focus:outline-none focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500/30 transition-all"
                  />
                </div>
                <button
                  type="submit"
                  className="px-3.5 py-2 bg-neutral-800 hover:bg-neutral-700 active:scale-95 text-white rounded-xl text-xs font-mono flex items-center gap-1.5 transition-all shrink-0 cursor-pointer font-medium"
                >
                  <Search className="w-3.5 h-3.5" />
                  <span>Analyze</span>
                </button>
              </form>

              <div className="flex items-center gap-1.5 text-xs text-neutral-400 font-mono flex-wrap">
                <span className="text-neutral-500 text-[11px]">Quick view:</span>
                {['torvalds', 'shadcn', 'antirez', 'octocat'].filter(u => u !== result.username).slice(0, 3).map((user) => (
                  <button
                    key={user}
                    onClick={() => handleAnalyze(user)}
                    className="px-2 py-1 rounded-lg bg-neutral-900 hover:bg-neutral-800 text-neutral-400 hover:text-white border border-neutral-800 text-[11px] transition-colors cursor-pointer active:scale-95"
                  >
                    @{user}
                  </button>
                ))}
              </div>
            </div>

            {/* Score & Profile Summary */}
            <ScoreSection data={result} />

            {/* 4 Dimension Breakdowns */}
            <ScoreBreakdown breakdown={result.breakdown} />

            {/* GitHub Overview Metrics */}
            <OverviewMetrics overview={result.overview} />

            {/* Curated Repository Highlights */}
            <RepositoryHighlights repositories={result.top_repositories} />

            {/* Data-Driven Actionable Recommendations */}
            <Recommendations recommendations={result.recommendations} />

            {/* Model Transparency & Signal Drawer */}
            <ModelTransparency features={result.features} />
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="w-full border-t border-neutral-800/80 bg-[#0b0f17] py-8 mt-auto text-xs text-neutral-500">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2">
            <span className="font-bold text-neutral-400">GitScore</span>
            <span>•</span>
            <span>Machine Learning GitHub Profile Strength Analyzer</span>
          </div>

          <div className="flex items-center gap-4 text-neutral-400 font-mono">
            <span>
              powered by origin{' '}
              <a
                href="https://github.com/saraswani"
                target="_blank"
                rel="noopener noreferrer"
                className="text-emerald-400 hover:underline"
              >
                @saraswani
              </a>
            </span>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;
