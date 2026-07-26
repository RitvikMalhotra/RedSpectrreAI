/** Application shell: fixed sidebar, top bar, scrollable content region. */

import type { ReactNode } from 'react';

import { Sidebar } from '@/components/Sidebar';
import { StatusPill } from '@/components/StatusPill';
import { useLogout } from '@/services/auth';
import { useHealth } from '@/services/health';

interface AppLayoutProps {
  title: string;
  subtitle?: string;
  children: ReactNode;
}

export function AppLayout({ title, subtitle, children }: AppLayoutProps) {
  const { data, isLoading, isError } = useHealth();
  const logout = useLogout();

  const tone = isLoading ? 'neutral' : isError || data?.status !== 'ok' ? 'bad' : 'good';
  const label = isLoading
    ? 'Checking backend'
    : isError
      ? 'Backend offline'
      : `Backend ${data?.status} · ${data?.database_dialect}`;

  return (
    <div className="flex h-full">
      <Sidebar />
      <div className="flex min-w-0 flex-1 flex-col">
        <header className="flex items-center justify-between border-b border-surface-800 bg-surface-900/60 px-8 py-5 backdrop-blur">
          <div>
            <h1 className="text-lg font-semibold text-slate-100">{title}</h1>
            {subtitle ? <p className="mt-0.5 text-sm text-slate-500">{subtitle}</p> : null}
          </div>
          <div className="flex items-center gap-4">
            <StatusPill tone={tone} label={label} />
            <button
              type="button"
              onClick={() => logout.mutate()}
              className="text-xs text-slate-500 transition-colors hover:text-slate-300"
            >
              Sign out
            </button>
          </div>
        </header>
        <main className="flex-1 overflow-y-auto p-8">
          <div className="animate-fade-in">{children}</div>
        </main>
      </div>
    </div>
  );
}