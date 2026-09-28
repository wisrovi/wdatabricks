"""Unit tests for forensic audit log model and options in wdatabricks."""

import pytest
from unittest.mock import MagicMock
from wdatabricks import WDatabricks, ForensicModel


def test_forensic_model_fields():
    fm = ForensicModel(
        table_name="users",
        action="INSERT",
        before=None,
        after='{"id": 1, "name": "Bob"}',
        created_at="2026-09-28T08:00:00Z",
    )
    assert fm.__tablename__ == "_forensic_audit_log"
    assert fm.table_name == "users"
    assert fm.action == "INSERT"


def test_wdatabricks_forensic_mode():
    cm = MagicMock()
    db = WDatabricks(connection_manager=cm, forensic=True)
    assert db.forensic is True

    db_disabled = WDatabricks(connection_manager=cm, forensic=False)
    assert db_disabled.forensic is False
