import json
from pathlib import Path

REQUIRED_KEYS = ("workspace_name", "default_model", "mcp_servers", "artifact_mode")


def validate_profile(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED_KEYS if k not in data]
    servers = data.get("mcp_servers", [])
    bad_servers = [s.get("name", "<unnamed>") for s in servers if s.get("transport") not in ("stdio", "sse", "http")]
    return {
        "valid": not missing and not bad_servers,
        "missing_keys": missing,
        "invalid_mcp_servers": bad_servers,
        "server_count": len(servers),
    }
