/** Route guard: redirects to /login when the session is not authenticated. */

import type { ReactNode } from 'react';
import { Navigate } from 'react-router-dom';

import { useAuthStatus } from '@/services/auth';

interface ProtectedRouteProps {
  children: ReactNode;
}

export function ProtectedRoute({ children }: ProtectedRouteProps) {
  const { data, isLoading, isError } = useAuthStatus();

  if (isLoading) {
    return (
      <div className="flex h-screen items-center justify-center bg-surface-950">
        <p className="text-sm text-slate-500">Checking session...</p>
      </div>
    );
  }

  if (isError || !data?.authenticated) {
    return <Navigate to="/login" replace />;
  }

  return <>{children}</>;
}