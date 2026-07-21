/** Dashboard.
 *
 * Milestone 1 renders live system status only. Assessment metrics, charts and
 * the activity timeline arrive in Milestones 2 and 5, once real data exists.
 */

import { useHealth } from '@/services/health';

interface StatCardProps {
  label: string;
  value: string;
  hint?: string;
}

function StatCard({ label, value, hint }: StatCardProps) {
  return (
    <div className="panel">
      <p className="panel-title">{label}</p>
      <p className="mt-3 font-mono text-xl text-slate-100">{value}</p>
      {hint ? <p className="mt-1 text-xs text-slate-500">{hint}</p> : null}
    </div>
  );
}

export function DashboardPage() {
  const { data, isLoading, isError, error } = useHealth();

  if (isLoading) {
    return (
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        {Array.from({ length: 4 }).map((_, index) => (
          <div key={index} className="h-24 animate-pulse rounded-lg bg-surface-850" />
        ))}
      </div>
    );
  }

  if (isError || !data) {
    return (
      <div className="panel border-accent/40">
        <p className="text-sm font-medium text-accent-soft">Cannot reach the backend</p>
        <p className="mt-2 text-sm text-slate-400">
          {error instanceof Error ? error.message : 'Unknown error.'}
        </p>
        <p className="mt-3 text-xs text-slate-500">
          Confirm the API is running on http://127.0.0.1:8000 and that CORS_ORIGINS
          includes this origin.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      <section className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <StatCard label="Service" value={data.status.toUpperCase()} hint={`v${data.version}`} />
        <StatCard label="Database" value={data.database} hint={data.database_dialect} />
        <StatCard label="AI provider" value={data.ai_provider} hint="configured, not yet wired" />
        <StatCard label="Environment" value={data.environment} />
      </section>

      <section className="panel">
        <p className="panel-title">Build progress</p>
        <ul className="mt-4 space-y-2 text-sm">
          <li className="flex items-center gap-3">
            <span className="h-1.5 w-1.5 rounded-full bg-emerald-500" />
            <span className="text-slate-300">Milestone 1 — foundation and end-to-end slice</span>
          </li>
          <li className="flex items-center gap-3">
            <span className="h-1.5 w-1.5 rounded-full bg-surface-600" />
            <span className="text-slate-500">Milestone 2 — assessments and targets</span>
          </li>
          <li className="flex items-center gap-3">
            <span className="h-1.5 w-1.5 rounded-full bg-surface-600" />
            <span className="text-slate-500">Milestone 3 — reconnaissance and findings</span>
          </li>
        </ul>
      </section>
    </div>
  );
}