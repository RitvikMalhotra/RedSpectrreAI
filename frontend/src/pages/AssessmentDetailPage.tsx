/** Single assessment: authorisation details and its targets. */

import { type FormEvent, useState } from 'react';
import { useParams } from 'react-router-dom';

import { ApiError } from '@/services/apiClient';
import { useAssessment, useUpdateAssessment } from '@/services/assessments';
import { useCreateTarget, useDeleteTarget, useTargets } from '@/services/targets';
import type { TargetType } from '@/types/api';

const TARGET_TYPES: TargetType[] = ['ip_address', 'domain', 'hostname', 'cidr'];

export function AssessmentDetailPage() {
  const { id } = useParams<{ id: string }>();
  const assessmentId = id ?? '';

  const { data: assessment, isLoading, isError } = useAssessment(assessmentId);
  const updateAssessment = useUpdateAssessment(assessmentId);
  const { data: targets } = useTargets(assessmentId);
  const createTarget = useCreateTarget(assessmentId);
  const deleteTarget = useDeleteTarget(assessmentId);

  const [authorizedBy, setAuthorizedBy] = useState('');
  const [targetType, setTargetType] = useState<TargetType>('domain');
  const [targetValue, setTargetValue] = useState('');

  if (isLoading) {
    return <div className="h-40 animate-pulse rounded-lg bg-surface-850" />;
  }

  if (isError || !assessment) {
    return (
      <div className="panel border-accent/40">
        <p className="text-sm text-accent-soft">Assessment not found.</p>
      </div>
    );
  }

  function handleAuthorize(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    updateAssessment.mutate({
      is_authorized: true,
      authorized_by: authorizedBy.trim() || null,
    });
  }

  function handleAddTarget(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (targetValue.trim().length === 0) return;
    createTarget.mutate(
      { type: targetType, value: targetValue.trim() },
      { onSuccess: () => setTargetValue('') },
    );
  }

  const scopeError =
    createTarget.error instanceof ApiError && createTarget.error.code === 'scope_not_authorized'
      ? createTarget.error.message
      : null;

  return (
    <div className="space-y-6">
      <section className="panel">
        <div className="flex items-center justify-between">
          <div>
            <p className="panel-title">Authorisation</p>
            <p className="mt-2 text-sm text-slate-300">
              {assessment.is_authorized
                ? `Authorised${assessment.authorized_by ? ` by ${assessment.authorized_by}` : ''}.`
                : 'Not yet authorised. Targets cannot be added until this is confirmed.'}
            </p>
          </div>
          {assessment.is_authorized ? (
            <span className="rounded-full bg-emerald-500/10 px-3 py-1 text-xs font-medium text-emerald-400 ring-1 ring-emerald-500/30">
              Authorised
            </span>
          ) : (
            <span className="rounded-full bg-amber-500/10 px-3 py-1 text-xs font-medium text-amber-400 ring-1 ring-amber-500/30">
              Not authorised
            </span>
          )}
        </div>

        {!assessment.is_authorized ? (
          <form onSubmit={handleAuthorize} className="mt-4 flex flex-wrap items-end gap-3">
            <div className="min-w-[220px] flex-1">
              <label className="panel-title" htmlFor="authorized-by">
                Authorised by (name / role)
              </label>
              <input
                id="authorized-by"
                value={authorizedBy}
                onChange={(event) => setAuthorizedBy(event.target.value)}
                placeholder="e.g. Jane Doe, CISO"
                className="mt-2 w-full rounded-md border border-surface-700 bg-surface-900 px-3 py-2 text-sm text-slate-200 outline-none focus:border-highlight"
              />
            </div>
            <button
              type="submit"
              disabled={updateAssessment.isPending}
              className="rounded-md bg-emerald-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-emerald-500 disabled:cursor-not-allowed disabled:opacity-50"
            >
              Confirm authorisation
            </button>
          </form>
        ) : null}
      </section>

      <section className="panel">
        <p className="panel-title">Targets</p>

        <form onSubmit={handleAddTarget} className="mt-4 flex flex-wrap items-end gap-3">
          <div>
            <label className="panel-title" htmlFor="target-type">
              Type
            </label>
            <select
              id="target-type"
              value={targetType}
              onChange={(event) => setTargetType(event.target.value as TargetType)}
              className="mt-2 rounded-md border border-surface-700 bg-surface-900 px-3 py-2 text-sm text-slate-200 outline-none focus:border-highlight"
            >
              {TARGET_TYPES.map((type) => (
                <option key={type} value={type}>
                  {type}
                </option>
              ))}
            </select>
          </div>
          <div className="min-w-[220px] flex-1">
            <label className="panel-title" htmlFor="target-value">
              Value
            </label>
            <input
              id="target-value"
              value={targetValue}
              onChange={(event) => setTargetValue(event.target.value)}
              placeholder="e.g. app.example.com"
              className="mt-2 w-full rounded-md border border-surface-700 bg-surface-900 px-3 py-2 text-sm text-slate-200 outline-none focus:border-highlight"
            />
          </div>
          <button
            type="submit"
            disabled={createTarget.isPending || targetValue.trim().length === 0}
            className="rounded-md bg-accent px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-accent-soft disabled:cursor-not-allowed disabled:opacity-50"
          >
            Add target
          </button>
        </form>

        {scopeError ? <p className="mt-3 text-sm text-accent-soft">{scopeError}</p> : null}

        <div className="mt-5 space-y-2">
          {targets && targets.length > 0 ? (
            targets.map((target) => (
              <div
                key={target.id}
                className="flex items-center justify-between rounded-md border border-surface-700 bg-surface-900 px-4 py-3"
              >
                <div>
                  <span className="mr-2 rounded bg-surface-800 px-2 py-0.5 font-mono text-xs text-slate-400">
                    {target.type}
                  </span>
                  <span className="text-sm text-slate-200">{target.value}</span>
                </div>
                <button
                  type="button"
                  onClick={() => deleteTarget.mutate(target.id)}
                  className="text-xs text-slate-500 hover:text-accent-soft"
                >
                  Remove
                </button>
              </div>
            ))
          ) : (
            <p className="text-sm text-slate-500">No targets added yet.</p>
          )}
        </div>
      </section>
    </div>
  );
}