/** Primary navigation.
 *
 * Routes for unbuilt modules are rendered as disabled entries rather than hidden,
 * so the intended shape of the application stays visible during development.
 */

import { NavLink } from 'react-router-dom';

interface NavItem {
  label: string;
  to: string;
  enabled: boolean;
}

const NAV_ITEMS: NavItem[] = [
  { label: 'Dashboard', to: '/', enabled: true },
  { label: 'Assessments', to: '/assessments', enabled: false },
  { label: 'Targets', to: '/targets', enabled: false },
  { label: 'Reconnaissance', to: '/recon', enabled: false },
  { label: 'Findings', to: '/findings', enabled: false },
  { label: 'AI Analysis', to: '/ai', enabled: false },
  { label: 'Attack Surface', to: '/attack-surface', enabled: false },
  { label: 'Notes', to: '/notes', enabled: false },
  { label: 'Reports', to: '/reports', enabled: false },
  { label: 'Settings', to: '/settings', enabled: false },
];

export function Sidebar() {
  return (
    <aside className="flex w-60 shrink-0 flex-col border-r border-surface-800 bg-surface-900">
      <div className="flex items-center gap-2.5 border-b border-surface-800 px-5 py-5">
        <span className="h-2.5 w-2.5 rounded-sm bg-accent" />
        <span className="text-sm font-semibold tracking-wide text-slate-100">
          RedSpectre<span className="text-accent"> AI</span>
        </span>
      </div>

      <nav className="flex-1 space-y-0.5 overflow-y-auto p-3">
        {NAV_ITEMS.map((item) =>
          item.enabled ? (
            <NavLink
              key={item.to}
              to={item.to}
              end
              className={({ isActive }) =>
                [
                  'block rounded-md px-3 py-2 text-sm transition-colors',
                  isActive
                    ? 'bg-surface-800 text-slate-100 shadow-[inset_2px_0_0_0] shadow-accent'
                    : 'text-slate-400 hover:bg-surface-850 hover:text-slate-200',
                ].join(' ')
              }
            >
              {item.label}
            </NavLink>
          ) : (
            <span
              key={item.to}
              title="Available in a later milestone"
              className="block cursor-not-allowed rounded-md px-3 py-2 text-sm text-slate-600"
            >
              {item.label}
            </span>
          ),
        )}
      </nav>

      <div className="border-t border-surface-800 px-5 py-4 text-[11px] leading-relaxed text-slate-600">
        Authorised assessments only. This tool documents and analyses; it does not
        exploit.
      </div>
    </aside>
  );
}