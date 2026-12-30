# Security Policy

## Reporting a Vulnerability

Please report security issues privately by opening a GitHub Security Advisory on `ColdStack-dev/colddata-mcp`.

## Built-In Safety Practices

- The hosted endpoint `https://colddata.dev/mcp` (and bridged legacy `https://data.coldstack.dev/mcp`) is strictly read-only and requires no authentication or API keys.
- Request payloads are size-capped at 16 KB and unsupported `MCP-Protocol-Version` headers receive HTTP 400.
- All 12 MCP tools read only reviewed public pricing tables, dated diff ledgers, public verifier/leaderboard/renewal previews, Croissant 1.1 provenance metadata, and 3-row public dataset samples.
