/** Login page: single shared password, no user accounts. */

import { type FormEvent, useState } from 'react';
import { Navigate, useNavigate } from 'react-router-dom';

import { ApiError } from '@/services/apiClient';
import { useAuthStatus, useLogin } from '@/services/auth';

export function LoginPage() {
  const [password, setPassword] = useState('');
  const { data, isLoading: isCheckingSession } = useAuthStatus();
  const login = useLogin();
  const navigate = useNavigate();

  if (!isCheckingSession && data?.authenticated) {
    return <Navigate to="/" replace />;
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    login.mutate(password, {
      onSuccess: () => navigate('/', { replace: true }),
    });
  }

  const errorMessage =
    login.error instanceof ApiError
      ? login.error.status === 401
        ? 'Incorrect password.'
        : login.error.message
      : null;

  return (
    <div className="flex h-screen items-center justify-center bg-surface-950">
      <form onSubmit={handleSubmit} className="panel w-full max-w-sm space-y-5">
        <div>
          <div className="flex items-center gap-2.5">
            <span className="h-2.5 w-2.5 rounded-sm bg-accent" />
            <span className="text-sm font-semibold tracking-wide text-slate-100">
              RedSpectre<span className="text-accent"> AI</span>
            </span>
          </div>
          <p className="mt-2 text-xs text-slate-500">
            Authorised assessments only. Enter the local access password.
          </p>
        </div>

        <div>
          <label htmlFor="password" className="panel-title">
            Password
          </label>
          <input
            id="password"
            type="password"
            autoFocus
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            className="mt-2 w-full rounded-md border border-surface-700 bg-surface-900 px-3 py-2 text-sm text-slate-200 outline-none focus:border-highlight"
          />
        </div>

        {errorMessage ? <p className="text-sm text-accent-soft">{errorMessage}</p> : null}

        <button
          type="submit"
          disabled={login.isPending || password.length === 0}
          className="w-full rounded-md bg-accent px-3 py-2 text-sm font-medium text-white transition-colors hover:bg-accent-soft disabled:cursor-not-allowed disabled:opacity-50"
        >
          {login.isPending ? 'Signing in...' : 'Sign in'}
        </button>
      </form>
    </div>
  );
}