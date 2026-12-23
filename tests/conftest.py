"""Keep tests away from the user's real log, audit and token files."""

import os
import tempfile
from pathlib import Path

import pytest

# Must be set before icici_mcp.auth is imported: its logger opens the file at import time.
_TMP = Path(tempfile.mkdtemp(prefix="icici-mcp-tests-"))
os.environ["ICICI_MCP_LOG_FILE"] = str(_TMP / "icici-mcp.log")


@pytest.fixture(autouse=True)
def _isolate_files(tmp_path, monkeypatch):
    monkeypatch.setattr("icici_mcp.server.AUDIT_LOG", tmp_path / "trading-audit.log")
    monkeypatch.setattr("icici_mcp.auth.TOKEN_FILE", tmp_path / "token.json")
