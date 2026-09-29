import React, { useState } from 'react';
import { Cpu, ChevronDown, ChevronUp, Database, Sliders } from 'lucide-react';
import type { FeatureMetrics } from '../types';

interface ModelTransparencyProps {
  features: FeatureMetrics;
}

export const ModelTransparency: React.FC<ModelTransparencyProps> = ({ features }) => {
  const [isExpanded, setIsExpanded] = useState(false);

  return (
    <div className="w-full mb-12 p-5 rounded-2xl bg-neutral-900/30 border border-neutral-800/80">
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex items-center justify-between cursor-pointer select-none"
      >
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 rounded-lg bg-neutral-800 border border-neutral-700 flex items-center justify-center text-purple-400">
            <Cpu className="w-4 h-4" />
          </div>
          <div>
            <h3 className="text-sm font-semibold text-white">ML Model Architecture & Transparency</h3>
            <p className="text-xs text-neutral-400">Random Forest Regressor • 100 Estimators • 19 Extracted Features</p>
          </div>
        </div>

        <button 
          type="button"
          className="text-neutral-400 hover:text-white p-1 rounded-md transition-colors"
        >
          {isExpanded ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
        </button>
      </div>

      {isExpanded && (
        <div className="mt-5 pt-4 border-t border-neutral-800 space-y-4 text-xs font-mono text-neutral-300">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="p-3.5 rounded-xl bg-neutral-950/70 border border-neutral-800/80">
              <div className="flex items-center gap-1.5 text-neutral-200 font-semibold mb-2">
                <Database className="w-3.5 h-3.5 text-emerald-400" />
                <span>Model Pipeline Specifications</span>
              </div>
              <ul className="space-y-1 text-neutral-400">
                <li>• <strong>Algorithm:</strong> Random Forest Regressor (Decision Tree Ensemble)</li>
                <li>• <strong>Objective:</strong> Continuous profile strength estimation [0–100]</li>
                <li>• <strong>Variance Reduction:</strong> Mean Squared Error split criterion</li>
                <li>• <strong>Evaluation:</strong> R² = 0.994, Test MAE = 2.01 points</li>
              </ul>
            </div>

            <div className="p-3.5 rounded-xl bg-neutral-950/70 border border-neutral-800/80">
              <div className="flex items-center gap-1.5 text-neutral-200 font-semibold mb-2">
                <Sliders className="w-3.5 h-3.5 text-purple-400" />
                <span>Extracted User Signal Snapshot</span>
              </div>
              <ul className="space-y-1 text-neutral-400">
                <li>• Profile Completeness: {features.profile_completeness}%</li>
                <li>• License Coverage: {features.repo_license_presence}%</li>
                <li>• Description Coverage: {features.repo_description_completeness}%</li>
                <li>• Recent Activity Velocity: {features.recent_activity}/100</li>
              </ul>
            </div>
          </div>

          <div className="p-3 rounded-lg bg-neutral-950/50 border border-neutral-800/60 text-neutral-400 font-sans leading-relaxed">
            <p>
              <strong>Methodology Statement:</strong> GitScore evaluates public GitHub metadata including profile completeness, recent repository updates, documentation presence, open-source licensing, and community reach. It is trained on realistic, structured developer profile archetypes and does not require private code access or OAuth tokens.
            </p>
          </div>
        </div>
      )}
    </div>
  );
};
