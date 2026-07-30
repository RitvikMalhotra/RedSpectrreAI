/**
 * Shared API types.
 *
 * Mirrors the backend Pydantic schemas. Kept hand-written for now; once the API
 * surface grows past Milestone 3 these should be generated from openapi.json so
 * the two sides cannot drift.
 */

export type ServiceStatus = 'ok' | 'degraded';
export type DatabaseStatus = 'connected' | 'unreachable';

export interface HealthResponse {
  status: ServiceStatus;
  app_name: string;
  version: string;
  environment: string;
  database: DatabaseStatus;
  database_dialect: string;
  ai_provider: string;
  timestamp: string;
}

export interface AuthStatus {
  authenticated: boolean;
}

export type AssessmentStatus = 'planning' | 'active' | 'completed' | 'archived';

export interface Assessment {
  id: string;
  name: string;
  client_name: string | null;
  status: AssessmentStatus;
  is_authorized: boolean;
  authorized_by: string | null;
  authorization_reference: string | null;
  scope_notes: string | null;
  scope_start_date: string | null;
  scope_end_date: string | null;
  notes: string | null;
  created_at: string;
  updated_at: string;
}

export interface AssessmentCreateInput {
  name: string;
  client_name?: string | null;
  status?: AssessmentStatus;
  is_authorized?: boolean;
  authorized_by?: string | null;
  authorization_reference?: string | null;
  scope_notes?: string | null;
  scope_start_date?: string | null;
  scope_end_date?: string | null;
  notes?: string | null;
}

export type AssessmentUpdateInput = Partial<AssessmentCreateInput>;

export type TargetType = 'ip_address' | 'domain' | 'hostname' | 'cidr';

export interface Target {
  id: string;
  assessment_id: string;
  type: TargetType;
  value: string;
  description: string | null;
  tags: string[];
  notes: string | null;
  created_at: string;
  updated_at: string;
}

export interface TargetCreateInput {
  type: TargetType;
  value: string;
  description?: string | null;
  tags?: string[];
  notes?: string | null;
}

/** Standard error envelope returned by every failing endpoint. */
export interface ApiErrorBody {
  error: {
    code: string;
    message: string;
    details: Record<string, unknown>;
  };
}
export type JobStatus = 'pending' | 'running' | 'completed' | 'failed';

export interface Job {
  id: string;
  target_id: string;
  job_type: string;
  status: JobStatus;
  error_message: string | null;
  started_at: string | null;
  completed_at: string | null;
  created_at: string;
  updated_at: string;
}

export type FindingCategory = 'dns' | 'http_headers' | 'tls_certificate';

export interface Finding {
  id: string;
  target_id: string;
  job_id: string;
  category: FindingCategory;
  title: string;
  detail: string | null;
  raw_data: unknown;
  created_at: string;
}