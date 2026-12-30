# keanu-apify-templates

Ready-to-import **n8n**, **Claude/Cursor MCP**, and **Python** templates for 4 zero-browser, zero-proxy Apify Actors by [konceptkreation](https://apify.com/konceptkreation) (**[KONCEPT KREAITON](https://konceptkreation.com/apis/)**).

- **API Docs, Pricing & FAQ:** [konceptkreation.com/apis/](https://konceptkreation.com/apis/)
- **Engineering Guides:** [konceptkreation.com/guides/](https://konceptkreation.com/guides/)
- **Machine-Readable LLM Reference:** [konceptkreation.com/llms.txt](https://konceptkreation.com/llms.txt)

No API keys are hardcoded anywhere in this repo. Every HTTP template sends `Authorization: Bearer {{$env.APIFY_TOKEN}}` via headers (never `?token=` in query strings).

## Actors

| Actor | Focus | Live Cloud Benchmark | Pricing (PPE) | Docs & Guide |
|---|---|---|---|---|
| **[`konceptkreation/ats-jobs-api-mcp`](https://apify.com/konceptkreation/ats-jobs-api-mcp)** *(primary)* | Live **Greenhouse, Lever (US/EU) & Ashby** JSON API — `postedWithinHours`, parsed salaries, `remoteOnly`, 152 verified seed boards, `0` recruiter emails | Direct: `1.83 s` (`256 MB`) · Seed 12 boards / `10,616` jobs: `7–16 s` (`512 MB`, `285 MB` peak) | `$0.0001` start + **`$0.00105–$0.0015`/job** (`Store discounts`) | [Docs](https://konceptkreation.com/apis/ats-jobs-api-mcp/) · [Guide](https://konceptkreation.com/guides/greenhouse-lever-ashby-api-mcp/) |
| [`konceptkreation/eu-recall-monitor`](https://apify.com/konceptkreation/eu-recall-monitor) | **EU Safety Gate (RAPEX)** + **FR RappelConso** recalls (GS1 GTIN check, deduplicated, zero PII; DE feed paused pending BVL license) | `~4 s` (`256 MB`) | `$0.005` start + `$0.0014–$0.002`/item (`Store discounts`) | [Docs](https://konceptkreation.com/apis/eu-recall-monitor/) · [Guide](https://konceptkreation.com/guides/eu-safety-gate-rappelconso-json-api/) |
| [`konceptkreation/de-logistics-risk-monitor`](https://apify.com/konceptkreation/de-logistics-risk-monitor) | **WSV PEGELONLINE** + **Autobahn GmbH** + **BBK NINA** civil alerts with `deltaOnly` mode | `2.76 s` (`256 MB`) | `$0.005` start + `$0.0014–$0.002`/item (`Store discounts`) | [Docs](https://konceptkreation.com/apis/de-logistics-risk-monitor/) · [Guide](https://konceptkreation.com/guides/pegelonline-autobahn-nina-n8n/) |
| [`konceptkreation/enisa-euvd-monitor`](https://apify.com/konceptkreation/enisa-euvd-monitor) | **ENISA EUVD** + **EU-KEV** + **CISA KEV** (ransomware flag, due date, CWEs, `deltaOnly`; no BSI CERT-Bund) | `~3 s` (`256 MB`) | `$0.005` start + `$0.0021–$0.003`/item (`Store discounts`) | [Docs](https://konceptkreation.com/apis/enisa-euvd-monitor/) · [Guide](https://konceptkreation.com/guides/enisa-euvd-vs-cisa-kev-monitoring/) |

## Quick Start

### 1. n8n (copy/import)
Import any workflow from [`n8n/`](./n8n/):
- [`n8n/ats-jobs-api-mcp.json`](./n8n/ats-jobs-api-mcp.json) — Remote AI/TypeScript roles posted in the last 24 h
- [`n8n/eu-recall-monitor.json`](./n8n/eu-recall-monitor.json) — Daily EU & FR product recall alerts
- [`n8n/de-logistics-risk-monitor.json`](./n8n/de-logistics-risk-monitor.json) — Hourly Rhine water levels, A1/A3/A9 closures & BBK NINA (`deltaOnly: true`)
- [`n8n/enisa-euvd-monitor.json`](./n8n/enisa-euvd-monitor.json) — Exploited CVEs across EUVD & CISA KEV (`deltaOnly: true`)

Set `APIFY_TOKEN` in your n8n environment variables before activating.

### 2. Claude Desktop / Cursor (Apify MCP)
See [`mcp/claude-desktop-config.json`](./mcp/claude-desktop-config.json). Recommended: hosted OAuth connector `https://mcp.apify.com`.

### 3. Python
```bash
pip install apify-client
export APIFY_TOKEN="your_apify_token"
python python/quickstart_ats_jobs.py
```

## Notes & Honest Limits
- **`ats-jobs-api-mcp`** reads **live public ATS JSON APIs** (your board list or up to `maxBoards` from 152 live-checked seed boards). It does **not** scrape LinkedIn, Indeed, Glassdoor, or Workday. Use `512 MB` RAM and default `concurrency: 1` for seed mode (some single boards like SpaceX/Anduril return `40–45 MB` of raw JSON; measured peak on Build `1.0.3`: `285 MB`).
- All 4 Actors run **without browsers or residential proxies**.
- Data outputs are informational public-data aggregations — verify critical decisions against the returned `source_url` / `url`.
- Provider legal notice (§ 5 DDG, Germany): [konceptkreation.com/impressum](https://konceptkreation.com/impressum) · [apify.com/konceptkreation](https://apify.com/konceptkreation).

## License
MIT (for the workflow templates and example scripts in this repository). Source data remains under each upstream provider's license.
