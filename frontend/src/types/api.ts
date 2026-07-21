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

/** Standard error envelope returned by every failing endpoint. */
export interface ApiErrorBody {
  error: {
    code: string;
    message: string;
    details: Record<string, unknown>;
  };
}