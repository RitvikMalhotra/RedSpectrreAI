/** Small coloured status indicator used across the dashboard. */

type Tone = 'good' | 'warn' | 'bad' | 'neutral';

const TONE_CLASSES: Record<Tone, string> = {
  good: 'bg-emerald-500/10 text-emerald-400 ring-emerald-500/30',
  warn: 'bg-amber-500/10 text-amber-400 ring-amber-500/30',
  bad: 'bg-accent/10 text-accent-soft ring-accent/30',
  neutral: 'bg-surface-700/40 text-slate-400 ring-surface-600',
};

interface StatusPillProps {
  tone: Tone;
  label: string;
}

export function StatusPill({ tone, label }: StatusPillProps) {
  return (
    <span
      className={`inline-flex items-center gap-2 rounded-full px-3 py-1 text-xs font-medium ring-1 ${TONE_CLASSES[tone]}`}
    >
      <span className="h-1.5 w-1.5 rounded-full bg-current" />
      {label}
    </span>
  );
}