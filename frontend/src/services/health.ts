/** Health resource: query key, fetcher and hook. */

import { useQuery } from '@tanstack/react-query';

import { apiClient } from '@/services/apiClient';
import type { HealthResponse } from '@/types/api';

export const healthKeys = {
  all: ['health'] as const,
};

export function fetchHealth(signal?: AbortSignal): Promise<HealthResponse> {
  return apiClient.get<HealthResponse>('/health', signal);
}

export function useHealth() {
  return useQuery({
    queryKey: healthKeys.all,
    queryFn: ({ signal }) => fetchHealth(signal),
    refetchInterval: 30_000,
  });
}