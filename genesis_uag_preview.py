"""GEN-UAG-001 R0.1: local-only, read-only MCP preview.

Not an admission service, public endpoint, or provider proxy.
"""
from genesis_contract import service_status


def genesis_status() -> dict:
    """Return an allowlisted subset of the existing service status."""
    status = service_status()
    return {
        "service": "genesis",
        "version": status["version"],
        "gateway": "GEN-UAG-001",
        "release": "0.1-preview",
        "mode": "read_only_local",
        "provider_execution": False,
    }


def discover_capabilities() -> dict:
    """Return this preview's tool catalog, not tenant entitlements."""
    return {
        "scope": "preview_only",
        "tools": [
            {"name": "genesis_status", "read_only": True},
            {"name": "discover_capabilities", "read_only": True},
        ],
        "tenant_access": False,
        "provider_execution": False,
        "warden_admission_granted": False,
    }


def build_mcp():
    from mcp.server.fastmcp import FastMCP
    from mcp.types import ToolAnnotations

    server = FastMCP("Genesis Gateway Preview")
    annotations = ToolAnnotations(
        readOnlyHint=True, destructiveHint=False, openWorldHint=False
    )
    server.tool(annotations=annotations)(genesis_status)
    server.tool(annotations=annotations)(discover_capabilities)
    return server


if __name__ == "__main__":
    # stdio only: never bind a public HTTP listener from this preview.
    build_mcp().run(transport="stdio")
