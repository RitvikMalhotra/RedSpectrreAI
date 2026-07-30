/** Finding resource: read-only list scoped to a target. */

import { useQuery } from '@tanstack/react-query';

import { apiClient } from '@/services/apiClient';
import type { Finding } from '@/types/api';

export function targetFindingsKey(assessmentId: string, targetId: string) {
  return ['assessments', assessmentId, 'targets', targetId, 'findings'] as const;
}

export function useFindings(assessmentId: string, targetId: string) {
  return useQuery({
    queryKey: targetFindingsKey(assessmentId, targetId),
    queryFn: ({ signal }) =>
      apiClient.get<Finding[]>(
        `/assessments/${assessmentId}/targets/${targetId}/findings`,
        signal,
      ),
    enabled: Boolean(assessmentId && targetId),
  });
}