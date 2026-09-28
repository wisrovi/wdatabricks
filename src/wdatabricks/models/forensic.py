"""Forensic Ghost Table Model for Databricks SQL."""

from typing import Optional
from pydantic import BaseModel, Field


class ForensicModel(BaseModel):
    """Ghost table model for forensic audit logging (_forensic_audit_log)."""

    __tablename__ = "_forensic_audit_log"

    id: Optional[str] = Field(default=None, description="primary autoincrement")
    table_name: str
    action: str
    before: Optional[str] = None
    after: Optional[str] = None
    created_at: Optional[str] = None
