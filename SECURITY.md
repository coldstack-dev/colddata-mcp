# Security Policy

## Reporting a Vulnerability

Please report security issues privately by opening a GitHub Security Advisory on `ColdStack-dev/colddata-mcp`.

## Built-In Safety Practices

- The hosted endpoint `https://data.coldstack.dev/mcp` is strictly read-only and requires no authentication or API keys.
- Request payloads are size-capped at 16 KB and unsupported `MCP-Protocol-Version` headers receive HTTP 400.
- The MCP endpoint reads only reviewed public catalog metadata and 3-row public dataset samples.
