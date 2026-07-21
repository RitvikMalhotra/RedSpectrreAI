/** Route definitions. */

import { Navigate, Route, Routes } from 'react-router-dom';

import { AppLayout } from '@/layouts/AppLayout';
import { DashboardPage } from '@/pages/DashboardPage';

export default function App() {
  return (
    <Routes>
      <Route
        path="/"
        element={
          <AppLayout title="Dashboard" subtitle="System status and assessment overview">
            <DashboardPage />
          </AppLayout>
        }
      />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}