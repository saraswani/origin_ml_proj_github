import React from 'react';
import { CheckCircle2, Loader2, Circle } from 'lucide-react';

interface LoadingProgressProps {
  currentStageText: string;
  username: string;
}

const STAGES = [
  'Fetching profile...',
  'Analyzing repositories...',
  'Calculating profile signals...',
  'Generating score...'
];

export const LoadingProgress: React.FC<LoadingProgressProps> = ({ currentStageText, username }) => {
  const currentIndex = STAGES.findIndex(s => s.toLowerCase() === currentStageText.toLowerCase());
  const activeIdx = currentIndex >= 0 ? currentIndex : 0;

  return (
    <div className="w-full max-w-md mx-auto my-20 p-8 rounded-2xl bg-neutral-900/60 border border-neutral-800 backdrop-blur-sm text-center">
      <div className="w-12 h-12 mx-auto mb-6 rounded-full bg-neutral-800/80 border border-neutral-700 flex items-center justify-center text-white">
        <Loader2 className="w-6 h-6 animate-spin text-emerald-400" />
      </div>

      <h2 className="text-lg font-semibold text-white mb-1 font-sans">
        Analyzing @{username}
      </h2>
      <p className="text-xs text-neutral-400 mb-8 font-mono">
        Running Random Forest profile regression pipeline
      </p>

      <div className="space-y-3.5 text-left max-w-xs mx-auto">
        {STAGES.map((stage, idx) => {
          const isDone = idx < activeIdx;
          const isCurrent = idx === activeIdx;
          const isPending = idx > activeIdx;

          return (
            <div 
              key={stage}
              className={`flex items-center gap-3 text-xs font-mono transition-all duration-300 ${
                isCurrent 
                  ? 'text-white font-medium pl-1' 
                  : isDone 
                  ? 'text-neutral-400' 
                  : 'text-neutral-600'
              }`}
            >
              {isDone && <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />}
              {isCurrent && <Loader2 className="w-4 h-4 text-emerald-400 animate-spin shrink-0" />}
              {isPending && <Circle className="w-4 h-4 text-neutral-700 shrink-0" />}
              
              <span>{stage}</span>
            </div>
          );
        })}
      </div>
    </div>
  );
};
