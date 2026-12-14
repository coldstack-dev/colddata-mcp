# ColdData Hosted MCP Server

Public, no-login **Streamable HTTP MCP server** for comparing verified developer infrastructure API costs and previewing ColdData datasets.

- **MCP Endpoint:** `https://data.coldstack.dev/mcp` (Streamable HTTP, JSON-RPC 2.0, `MCP-Protocol-Version: 2025-06-18`)
- **Authentication:** None required (read-only)
- **Catalog & Guide:** [`https://data.coldstack.dev/llms.txt`](https://data.coldstack.dev/llms.txt)
- **Pricing Disclosure:** All MCP queries, interactive web calculators, and 3-row dataset previews are permanently free. Optional full CSV/JSONL dataset downloads are one-time paid purchases via Stripe.

## Available Read-Only Tools

1. `list_datasets`: Lists all 13 verified ColdData packs with row counts, USD prices, public sample URLs, interactive calculator URLs, and checkout links.
2. `preview_dataset`: Returns the reviewed 3-row public sample for any dataset code (`pricing`, `llm`, `scraping`, `database`, `banks`, `jobs`, `leasing`, `models`, `global`, `training`, `awards`, `radar`, `eval`).
3. `compare_email_api_costs`: Compares verified monthly transactional email API costs across 11 providers (AWS SES, Resend, Mailtrap, Mailgun, Postmark, SMTP2GO, MailerSend, Loops, Bird, SendGrid, Brevo).
4. `compare_llm_api_costs`: Compares verified input, output, cached read, and batch token costs across 9 frontier LLM providers.
5. `compare_scraping_api_costs`: Compares verified web scraping and search API costs across 7 providers (Context.dev, Firecrawl, ScrapingBee, Tavily, Exa, Serper, Apify) by identical unit (`page`, `json_page`, `js_page`, or `query`).
6. `compare_database_api_costs`: Calculates AWS Aurora Standard vs I/O-Optimized break-even (`mode: "aurora_breakeven"`) and Neon Launch vs Supabase Pro Postgres budget crossover (`mode: "postgres_budget"`).

## Live Interactive Calculators

- Email APIs (11 providers): https://data.coldstack.dev/compare/email-apis
- LLM Token Pricing (9 providers): https://data.coldstack.dev/compare/llm-apis
- Web Scraping & Search APIs (7 providers): https://data.coldstack.dev/compare/scraping-apis
- Cloud Databases & Aurora Break-Even (8 providers): https://data.coldstack.dev/compare/database-apis

## Quick Test (`curl`)

```bash
curl -sS https://data.coldstack.dev/mcp \
  -H "Content-Type: application/json" \
  -H "MCP-Protocol-Version: 2025-06-18" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## License

Apache-2.0 — maintained by ColdStack LLC.

## Quick Local Validation

```bash
python3 -m unittest discover -s tests -v
```

## Limitations

- The hosted MCP server is read-only and returns reviewed public pricing data and 3-row samples only.
- Pricing datasets reflect published public vendor rates at their recorded capture dates and should be verified on each official vendor pricing page before purchase.
- Full CSV/JSONL archives are optional paid one-time downloads delivered separately through Stripe checkout.
