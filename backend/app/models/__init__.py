"""ORM models.

Every model must be imported here. Alembic's autogenerate compares the database
against ``Base.metadata``, which is only populated by imported modules.
"""

from app.models.app_setting import AppSetting
from app.models.assessment import Assessment, AssessmentStatus
from app.models.finding import Finding, FindingCategory
from app.models.job import Job, JobStatus
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin
from app.models.target import Target, TargetType

__all__ = [
    "AppSetting",
    "Assessment",
    "AssessmentStatus",
    "Finding",
    "FindingCategory",
    "Job",
    "JobStatus",
    "Target",
    "TargetType",
    "TimestampMixin",
    "UUIDPrimaryKeyMixin",
]