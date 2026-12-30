# ColdData Hosted MCP Server

Public, no-login **Streamable HTTP MCP server** for ColdData (`colddata.dev`): compare verified developer infrastructure API costs, inspect dated price changes, explore 61 executable Harbor-format verifier tasks, play JudgeTrap, and preview all 17 ColdData datasets.

- **MCP Endpoint:** `https://colddata.dev/mcp` (Streamable HTTP, JSON-RPC 2.0, `MCP-Protocol-Version: 2025-06-18`; legacy `https://data.coldstack.dev/mcp` remains bridged)
- **Authentication:** None required (read-only)
- **Catalog & Guide:** [`https://colddata.dev/llms.txt`](https://colddata.dev/llms.txt) · [`https://colddata.dev/mcp`](https://colddata.dev/mcp)
- **Pricing Disclosure:** All 12 MCP tools, interactive web calculators, verifier previews, and 3-row dataset samples are permanently free. Optional full CSV/JSONL/Harbor archives are one-time paid downloads via Stripe.

## Available Read-Only Tools (12)

1. `list_datasets`: Lists all 17 verified ColdData packs with row counts, USD prices, public sample URLs, interactive calculator URLs, checkout links (when live sales are enabled), and `archive_note` where a dated archive leaves out newer checks.
2. `preview_dataset`: Returns the reviewed 3-row public sample for any pack code (`pricing`, `llm`, `scraping`, `database`, `banks`, `jobs`, `leasing`, `models`, `global`, `training`, `awards`, `radar`, `eval`, `renewals2027`, `sec300`, `verifiers61`, `api_pricing_20261229`).
3. `compare_email_api_costs`: Ranks verified monthly transactional email API costs across 6 providers (AWS SES, Resend, Mailtrap, Mailgun, Postmark, SMTP2GO), or 7 with `include_annual` (adding MailerSend), with optional `domains` (ranks verified domain limits first and flags unverified caps). Loops, Bird, SendGrid, and Brevo are included in the 11-provider dataset and email calculator page.
4. `compare_llm_api_costs`: Compares verified input, output, cached read, and confirmed batch token costs across 9 frontier LLM providers.
5. `compare_scraping_api_costs`: Compares verified web scraping and search API costs across 7 providers (Context.dev, Firecrawl, ScrapingBee, Tavily, Exa, Serper, Apify) by identical unit (`page`, `json_page`, `js_page`, or `query`) and quantity (`1000`, `10000`, `100000`), with optional `include_annual`. Returns `cost_basis`, `first_month_payment`, `first_month_payment_ranking`, prepaid top-up terms (`payment`), Serper 6-month expiry math (`prepaid_pack`), Exa monthly credit plan rules (`credit_plan`), Firecrawl extra credits, and documented yearly bills (`yearly_plan`).
6. `compare_database_api_costs`: Calculates AWS Aurora Standard vs I/O-Optimized break-even (`mode: "aurora_breakeven"`) and Neon Launch vs Supabase Pro Postgres budget crossover (`mode: "postgres_budget"`).
7. `get_pricing_diffs`: Reads dated API pricing and fine-print ledger events newest first, filterable by `vertical`, `vendor`, `event_type`, `include_unverified` (default `false`), and `limit` (default `20`).
8. `get_judge_trap_sample`: Returns 8 blind JudgeTrap grounding pairs and heuristic baselines. Pass `include_answers: true` to reveal ground-truth spans and explanations.
9. `get_dataset_croissant`: Returns the MLCommons Croissant 1.1 JSON-LD provenance and EU AI Act Art. 53(1)(d) metadata document for any pack code.
10. `list_verifier_suites`: Previews 61 Harbor-format tasks across BackofficeBench (5), KernelBench (6), SECSP500Bench (15), and FreshOSS (35), plus ExtractBench and JudgeTrap summaries.
11. `get_cost_leaderboard`: Returns the 240-run cross-model cost, accuracy, and latency scorecard across ExtractBench and BackofficeBench (no arguments).
12. `preview_us_it_renewals`: Returns 40 stratified US federal IT contracts expiring in 2027 plus the 20,744-contract / $154.28B summary (no arguments; expiry does not guarantee renewal).

## Live Interactive Calculators & Public Reports

- Executable Verifier Suites: https://colddata.dev/verifiers
- Cost Leaderboard: https://colddata.dev/leaderboard
- JudgeTrap Blind Game: https://colddata.dev/judge-trap
- Price & Fine-Print Ledger: https://colddata.dev/diffs
- 2027 US Federal IT Renewals: https://colddata.dev/renewals
- Email APIs (11 providers): https://colddata.dev/compare/email-apis
- LLM Token Pricing (9 providers): https://colddata.dev/compare/llm-apis
- Web Scraping & Search APIs (7 providers): https://colddata.dev/compare/scraping-apis
- Cloud Databases & Aurora Break-Even (8 providers): https://colddata.dev/compare/database-apis
- Verification Status: https://colddata.dev/status

## Part of the Cold Ecosystem

- All Cold Tools Directory: https://colddata.dev/tools
- ColdStack (memory, voice & cartridges for AI agents): https://coldstack.dev
- ColdBench (open public agent benchmarks): https://coldbench.dev
- ColdEval (human feedback for model training): https://coldeval.dev
- ColdScout (evidence-backed sales leads): https://coldscout.dev

## Quick Test (`curl`)

```bash
curl -sS https://colddata.dev/mcp \
  -H "Content-Type: application/json" \
  -H "MCP-Protocol-Version: 2025-06-18" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## Quick Local Validation

```bash
python3 -m unittest discover -s tests -v
```

## License

Apache-2.0 — maintained by ColdStack LLC.

## Limitations

- The hosted MCP server is read-only and returns reviewed public pricing data, evaluation previews, provenance documents, and 3-row samples only.
- Pricing datasets reflect published public vendor rates at their recorded capture dates and should be verified on each official vendor pricing page before purchase.
- Full CSV/JSONL/Harbor archives are optional paid one-time downloads delivered separately through Stripe checkout.
