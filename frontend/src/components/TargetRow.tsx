/** A single target row: value/type, a scan trigger, live job status, and findings. */

import { useState } from 'react';

import { useFindings } from '@/services/findings';
import { useScans, useStartScan } from '@/services/scans';
import type { Target } from '@/types/api';

const CATEGORY_LABEL: Record<string, string> = {
  dns: 'DNS',
  http_headers: 'HTTP',
  tls_certificate: 'TLS',
};

interface TargetRowProps {
  assessmentId: string;
  target: Target;
  onRemove: (targetId: string) => void;
}

export function TargetRow({ assessmentId, target, onRemove }: TargetRowProps) {
  const [expanded, setExpanded] = useState(false);
  const { data: scans } = useScans(assessmentId, target.id);
  const { data: findings } = useFindings(assessmentId, target.id);
  const startScan = useStartScan(assessmentId, target.id);

  const latestJob = scans?.[0];
  const isScanRunning = latestJob?.status === 'pending' || latestJob?.status === 'running';

  return (
    <div className="rounded-md border border-surface-700 bg-surface-900 px-4 py-3">
      <div className="flex items-center justify-between">
        <div>
          <span className="mr-2 rounded bg-surface-800 px-2 py-0.5 font-mono text-xs text-slate-400">
            {target.type}
          </span>
          <span className="text-sm text-slate-200">{target.value}</span>
        </div>
        <div className="flex items-center gap-3">
          {latestJob ? (
            <span
              className={
                latestJob.status === 'completed'
                  ? 'text-xs text-emerald-400'
                  : latestJob.status === 'failed'
                    ? 'text-xs text-accent-soft'
                    : 'text-xs text-highlight-soft'
              }
            >
              {latestJob.status}
            </span>
          ) : null}
          <button
            type="button"
            onClick={() => startScan.mutate()}
            disabled={isScanRunning || startScan.isPending}
            className="rounded-md bg-highlight px-3 py-1.5 text-xs font-medium text-white transition-colors hover:bg-highlight-soft disabled:cursor-not-allowed disabled:opacity-50"
          >
            {isScanRunning ? 'Scanning...' : 'Scan'}
          </button>
          <button
            type="button"
            onClick={() => setExpanded((value) => !value)}
            className="text-xs text-slate-500 hover:text-slate-300"
          >
            {expanded ? 'Hide findings' : 'Show findings'}
          </button>
          <button
            type="button"
            onClick={() => onRemove(target.id)}
            className="text-xs text-slate-500 hover:text-accent-soft"
          >
            Remove
          </button>
        </div>
      </div>

      {expanded ? (
        <div className="mt-3 space-y-2 border-t border-surface-800 pt-3">
          {latestJob?.status === 'failed' ? (
            <p className="text-xs text-accent-soft">{latestJob.error_message}</p>
          ) : null}
          {findings && findings.length > 0 ? (
            findings.map((finding) => (
              <div key={finding.id} className="rounded bg-surface-850 px-3 py-2">
                <div className="flex items-center gap-2">
                  <span className="rounded bg-surface-800 px-1.5 py-0.5 font-mono text-[10px] text-slate-500">
                    {CATEGORY_LABEL[finding.category] ?? finding.category}
                  </span>
                  <span className="text-xs font-medium text-slate-200">{finding.title}</span>
                </div>
                {finding.detail ? (
                  <p className="mt-1 text-xs text-slate-500">{finding.detail}</p>
                ) : null}
              </div>
            ))
          ) : (
            <p className="text-xs text-slate-500">No findings yet. Run a scan to populate this.</p>
          )}
        </div>
      ) : null}
    </div>
  );
}