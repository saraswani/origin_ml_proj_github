import { GitBranch } from 'lucide-react';

interface NavbarProps {
  onReset: () => void;
  isAnalyzed?: boolean;
}

export const Navbar: React.FC<NavbarProps> = ({ onReset, isAnalyzed }) => {
  return (
    <header className="w-full border-b border-neutral-800 bg-[#0b0f17]/90 backdrop-blur-md sticky top-0 z-40">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
        <div 
          onClick={onReset}
          className="flex items-center gap-3 cursor-pointer group select-none"
        >
          <div className="w-9 h-9 rounded-lg bg-neutral-900 border border-neutral-700 flex items-center justify-center text-emerald-400 group-hover:border-emerald-500/50 transition-colors">
            <GitBranch className="w-5 h-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="font-bold text-lg tracking-tight text-white">GitScore</span>
              <span className="text-[11px] font-mono px-1.5 py-0.5 rounded bg-neutral-800 text-neutral-400 border border-neutral-700">ML v1.0</span>
            </div>
          </div>
        </div>

        <div className="flex items-center gap-4">
          {isAnalyzed && (
            <button
              onClick={onReset}
              className="text-xs font-mono text-neutral-400 hover:text-white px-3 py-1.5 rounded-lg border border-neutral-800 hover:border-neutral-700 transition-colors cursor-pointer"
            >
              Analyze Another
            </button>
          )}
        </div>
      </div>
    </header>
  );
};
