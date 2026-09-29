import React from 'react';
import { AlertTriangle, RefreshCw, ArrowLeft } from 'lucide-react';

interface ErrorBannerProps {
  message: string;
  onRetry: () => void;
  onReset: () => void;
}

export const ErrorBanner: React.FC<ErrorBannerProps> = ({ message, onRetry, onReset }) => {
  return (
    <div className="w-full max-w-lg mx-auto my-16 p-6 rounded-2xl bg-rose-950/20 border border-rose-900/40 text-center backdrop-blur-sm">
      <div className="w-12 h-12 mx-auto mb-4 rounded-full bg-rose-900/30 border border-rose-800/50 flex items-center justify-center text-rose-400">
        <AlertTriangle className="w-6 h-6" />
      </div>

      <h3 className="text-base font-semibold text-white mb-2 font-sans">
        Analysis Unavailable
      </h3>

      <p className="text-sm text-neutral-300 mb-6 leading-relaxed">
        {message}
      </p>

      <div className="flex items-center justify-center gap-3">
        <button
          onClick={onReset}
          className="px-4 py-2 rounded-lg bg-neutral-900 hover:bg-neutral-800 text-neutral-300 text-xs font-mono border border-neutral-700 transition-colors flex items-center gap-1.5 cursor-pointer"
        >
          <ArrowLeft className="w-3.5 h-3.5" />
          <span>Back to Search</span>
        </button>
        <button
          onClick={onRetry}
          className="px-4 py-2 rounded-lg bg-rose-600 hover:bg-rose-500 text-white text-xs font-mono font-medium transition-colors flex items-center gap-1.5 cursor-pointer"
        >
          <RefreshCw className="w-3.5 h-3.5" />
          <span>Try Again</span>
        </button>
      </div>
    </div>
  );
};
