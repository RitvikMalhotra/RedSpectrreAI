/** Recon scan (job) resource: start a scan and poll its status while active. */

import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { apiClient } from '@/services/apiClient';
import { targetFindingsKey } from '@/services/findings';
import type { Job } from '@/types/api';

export const scanKeys = {
  byTarget: (assessmentId: string, targetId: string) =>
    ['assessments', assessmentId, 'targets', targetId, 'scans'] as const,
};

const ACTIVE_STATUSES = new Set(['pending', 'running']);

export function useScans(assessmentId: string, targetId: string) {
  return useQuery({
    queryKey: scanKeys.byTarget(assessmentId, targetId),
    queryFn: ({ signal }) =>
      apiClient.get<Job[]>(`/assessments/${assessmentId}/targets/${targetId}/scans`, signal),
    enabled: Boolean(assessmentId && targetId),
    refetchInterval: (query) => {
      const jobs = query.state.data;
      const hasActiveJob = jobs?.some((job) => ACTIVE_STATUSES.has(job.status));
      return hasActiveJob ? 2000 : false;
    },
  });
}

export function useStartScan(assessmentId: string, targetId: string) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: () =>
      apiClient.post<Job>(`/assessments/${assessmentId}/targets/${targetId}/scans`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: scanKeys.byTarget(assessmentId, targetId) });
      queryClient.invalidateQueries({ queryKey: targetFindingsKey(assessmentId, targetId) });
    },
  });
}