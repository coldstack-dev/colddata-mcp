# Contributing to `colddata-mcp`

Bug reports, documentation fixes, and manifest improvements for the hosted ColdData MCP server are welcome.

## Principles
- **Zero external test dependencies:** Keep validation tests on Python 3.10+ stdlib so anyone can run them cleanly offline.
- **Accuracy against live responses:** Keep `server.json` and `README.md` strictly aligned with the live tools, pack codes, and response shapes at `https://colddata.dev/mcp`.
- **No secrets or private data:** Never commit credentials, private paths, or internal hostnames.

## Local Checks
```bash
python3 -m unittest discover -s tests -v
```
