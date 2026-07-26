/** Route definitions. */

import { Navigate, Route, Routes } from 'react-router-dom';

import { ProtectedRoute } from '@/components/ProtectedRoute';
import { AppLayout } from '@/layouts/AppLayout';
import { AssessmentDetailPage } from '@/pages/AssessmentDetailPage';
import { AssessmentsPage } from '@/pages/AssessmentsPage';
import { DashboardPage } from '@/pages/DashboardPage';
import { LoginPage } from '@/pages/LoginPage';

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />

      <Route
        path="/"
        element={
          <ProtectedRoute>
            <AppLayout title="Dashboard" subtitle="System status and assessment overview">
              <DashboardPage />
            </AppLayout>
          </ProtectedRoute>
        }
      />

      <Route
        path="/assessments"
        element={
          <ProtectedRoute>
            <AppLayout title="Assessments" subtitle="Manage authorised engagements">
              <AssessmentsPage />
            </AppLayout>
          </ProtectedRoute>
        }
      />

      <Route
        path="/assessments/:id"
        element={
          <ProtectedRoute>
            <AppLayout title="Assessment" subtitle="Authorisation and targets">
              <AssessmentDetailPage />
            </AppLayout>
          </ProtectedRoute>
        }
      />

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}