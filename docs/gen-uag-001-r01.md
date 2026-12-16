# GEN-UAG-001 R0.1 — local MCP preview

Additive experiment using the existing Genesis status contract. Production HTTP handler, Dockerfile and default requirements are unchanged.

## Local verification

```sh
python -m pip install -r requirements-uag-preview.txt
python -m unittest discover -s tests -v
python genesis_uag_preview.py
```

The last command launches a local stdio MCP server, not a remote ChatGPT endpoint. Tools: genesis_status and discover_capabilities. Discovery returns a fixed preview catalog, not tenant entitlements. No provider execution, tenant records, credentials, financial operations or authority grants are exposed.

## Promotion gate

Pin and verify dependencies; run unit and MCP client integration tests; review schemas; implement authenticated Streamable HTTP with token verification, DigitalMe binding, per-request Warden authorization and redacted River evidence. Test unauthorized scopes and cross-tenant denial. Review deployment separately. Read-only annotations describe intent, not enforcement.
