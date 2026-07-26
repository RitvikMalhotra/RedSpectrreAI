/** Authentication resource: login, logout, current session status. */

import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { apiClient } from '@/services/apiClient';
import type { AuthStatus } from '@/types/api';

export const authKeys = {
  status: ['auth', 'status'] as const,
};

export function fetchAuthStatus(signal?: AbortSignal): Promise<AuthStatus> {
  return apiClient.get<AuthStatus>('/auth/me', signal);
}

export function useAuthStatus() {
  return useQuery({
    queryKey: authKeys.status,
    queryFn: ({ signal }) => fetchAuthStatus(signal),
    retry: false,
    refetchOnWindowFocus: false,
  });
}

export function useLogin() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (password: string) => apiClient.post<AuthStatus>('/auth/login', { password }),
    onSuccess: (data) => {
      queryClient.setQueryData(authKeys.status, data);
    },
  });
}

export function useLogout() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: () => apiClient.post<void>('/auth/logout'),
    onSuccess: () => {
      queryClient.setQueryData(authKeys.status, { authenticated: false });
      queryClient.clear();
    },
  });
}