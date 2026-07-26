/** Assessments list with an inline creation form. */

import { type FormEvent, useState } from 'react';
import { Link } from 'react-router-dom';

import { useAssessments, useCreateAssessment } from '@/services/assessments';

const STATUS_TONE: Record<string, string> = {
  planning: 'text-slate-400',
  active: 'text-highlight-soft',
  completed: 'text-emerald-400',
  archived: 'text-slate-600',
};

export function AssessmentsPage() {
  const { data: assessments, isLoading, isError } = useAssessments();
  const createAssessment = useCreateAssessment();

  const [name, setName] = useState('');
  const [clientName, setClientName] = useState('');

  function handleCreate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (name.trim().length === 0) return;

    createAssessment.mutate(
      { name: name.trim(), client_name: clientName.trim() || null },
      {
        onSuccess: () => {
          setName('');
          setClientName('');
        },
      },
    );
  }

  return (
    <div className="space-y-6">
      <form onSubmit={handleCreate} className="panel flex flex-wrap items-end gap-3">
        <div className="min-w-[220px] flex-1">
          <label className="panel-title" htmlFor="assessment-name">
            Assessment name
          </label>
          <input
            id="assessment-name"
            value={name}
            onChange={(event) => setName(event.target.value)}
            placeholder="e.g. Acme Corp External Perimeter Review"
            className="mt-2 w-full rounded-md border border-surface-700 bg-surface-900 px-3 py-2 text-sm text-slate-200 outline-none focus:border-highlight"
          />
        </div>
        <div className="min-w-[180px] flex-1">
          <label className="panel-title" htmlFor="assessment-client">
            Client (optional)
          </label>
          <input
            id="assessment-client"
            value={clientName}
            onChange={(event) => setClientName(event.target.value)}
            placeholder="e.g. Acme Corp"
            className="mt-2 w-full rounded-md border border-surface-700 bg-surface-900 px-3 py-2 text-sm text-slate-200 outline-none focus:border-highlight"
          />
        </div>
        <button
          type="submit"
          disabled={createAssessment.isPending || name.trim().length === 0}
          className="rounded-md bg-accent px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-accent-soft disabled:cursor-not-allowed disabled:opacity-50"
        >
          {createAssessment.isPending ? 'Creating...' : 'New assessment'}
        </button>
      </form>

      {isLoading ? (
        <div className="space-y-2">
          {Array.from({ length: 3 }).map((_, index) => (
            <div key={index} className="h-16 animate-pulse rounded-lg bg-surface-850" />
          ))}
        </div>
      ) : isError ? (
        <div className="panel border-accent/40">
          <p className="text-sm text-accent-soft">Could not load assessments.</p>
        </div>
      ) : assessments && assessments.length > 0 ? (
        <div className="space-y-2">
          {assessments.map((assessment) => (
            <Link
              key={assessment.id}
              to={`/assessments/${assessment.id}`}
              className="panel flex items-center justify-between transition-colors hover:border-surface-600"
            >
              <div>
                <p className="text-sm font-medium text-slate-100">{assessment.name}</p>
                <p className="mt-1 text-xs text-slate-500">
                  {assessment.client_name ?? 'No client specified'}
                </p>
              </div>
              <div className="flex items-center gap-3">
                {assessment.is_authorized ? (
                  <span className="text-xs text-emerald-400">Authorised</span>
                ) : (
                  <span className="text-xs text-amber-400">Not authorised</span>
                )}
                <span
                  className={`text-xs uppercase tracking-wide ${STATUS_TONE[assessment.status] ?? 'text-slate-400'}`}
                >
                  {assessment.status}
                </span>
              </div>
            </Link>
          ))}
        </div>
      ) : (
        <div className="panel">
          <p className="text-sm text-slate-500">
            No assessments yet. Create one above to get started.
          </p>
        </div>
      )}
    </div>
  );
}