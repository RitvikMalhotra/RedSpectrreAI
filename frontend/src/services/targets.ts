/** Target resource: queries and mutations, scoped to a parent assessment. */

import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { apiClient } from '@/services/apiClient';
import type { Target, TargetCreateInput } from '@/types/api';

export const targetKeys = {
  byAssessment: (assessmentId: string) => ['assessments', assessmentId, 'targets'] as const,
};

export function useTargets(assessmentId: string) {
  return useQuery({
    queryKey: targetKeys.byAssessment(assessmentId),
    queryFn: ({ signal }) =>
      apiClient.get<Target[]>(`/assessments/${assessmentId}/targets`, signal),
    enabled: Boolean(assessmentId),
  });
}

export function useCreateTarget(assessmentId: string) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: TargetCreateInput) =>
      apiClient.post<Target>(`/assessments/${assessmentId}/targets`, input),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: targetKeys.byAssessment(assessmentId) });
    },
  });
}

export function useDeleteTarget(assessmentId: string) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (targetId: string) =>
      apiClient.delete<void>(`/assessments/${assessmentId}/targets/${targetId}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: targetKeys.byAssessment(assessmentId) });
    },
  });
}