/** Assessment resource: queries and mutations. */

import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { apiClient } from '@/services/apiClient';
import type { Assessment, AssessmentCreateInput, AssessmentUpdateInput } from '@/types/api';

export const assessmentKeys = {
  all: ['assessments'] as const,
  detail: (id: string) => ['assessments', id] as const,
};

export function useAssessments() {
  return useQuery({
    queryKey: assessmentKeys.all,
    queryFn: ({ signal }) => apiClient.get<Assessment[]>('/assessments', signal),
  });
}

export function useAssessment(id: string) {
  return useQuery({
    queryKey: assessmentKeys.detail(id),
    queryFn: ({ signal }) => apiClient.get<Assessment>(`/assessments/${id}`, signal),
    enabled: Boolean(id),
  });
}

export function useCreateAssessment() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: AssessmentCreateInput) =>
      apiClient.post<Assessment>('/assessments', input),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: assessmentKeys.all });
    },
  });
}

export function useUpdateAssessment(id: string) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: AssessmentUpdateInput) =>
      apiClient.patch<Assessment>(`/assessments/${id}`, input),
    onSuccess: (data) => {
      queryClient.setQueryData(assessmentKeys.detail(id), data);
      queryClient.invalidateQueries({ queryKey: assessmentKeys.all });
    },
  });
}

export function useDeleteAssessment() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: string) => apiClient.delete<void>(`/assessments/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: assessmentKeys.all });
    },
  });
}