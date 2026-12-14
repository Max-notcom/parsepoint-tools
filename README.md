# parsepoint tools for AI agents and developers

Two hosted [MCP](https://modelcontextprotocol.io) tools for AI agents (Claude, Cursor, VS Code Copilot, and any MCP client). Both run on [Apify](https://apify.com/parsepoint) through Apify's official MCP server, so there is nothing to install or host.

| Tool | What it does | MCP URL |
|---|---|---|
| **Career Site Jobs** | Live job listings from Greenhouse, Lever, Ashby, Workable and SmartRecruiters career pages: titles, locations, remote status, salaries, descriptions. Also tracks new and removed jobs. | `https://mcp.apify.com?tools=parsepoint/career-site-jobs-scraper` |
| **PDF to Markdown & OCR** | Turn PDFs and scanned images into clean Markdown or text, with tables, two-column layouts and OCR in 29 languages. Good for RAG and LLM pipelines. | `https://mcp.apify.com?tools=parsepoint/pdf-to-markdown-ocr` |

Want both? Use `https://mcp.apify.com?tools=parsepoint/career-site-jobs-scraper,parsepoint/pdf-to-markdown-ocr`

## Connect

Sign in with your Apify account when your client asks (OAuth). A free Apify account includes monthly credit that covers thousands of jobs or pages.

**Claude (desktop or claude.ai):** Settings → Connectors → Add custom connector → paste the MCP URL.

**Cursor** (`~/.cursor/mcp.json`):
```json
{
  "mcpServers": {
    "career-jobs": { "url": "https://mcp.apify.com?tools=parsepoint/career-site-jobs-scraper" },
    "pdf-ocr": { "url": "https://mcp.apify.com?tools=parsepoint/pdf-to-markdown-ocr" }
  }
}
```

**VS Code** (`.vscode/mcp.json`):
```json
{
  "servers": {
    "career-jobs": { "type": "http", "url": "https://mcp.apify.com?tools=parsepoint/career-site-jobs-scraper" },
    "pdf-ocr": { "type": "http", "url": "https://mcp.apify.com?tools=parsepoint/pdf-to-markdown-ocr" }
  }
}
```

**Clients without OAuth:** send the header `Authorization: Bearer <your Apify API token>`.

## Example prompts

- "List Stripe's and Notion's open remote engineering jobs with salary ranges."
- "Which of these 20 companies posted new data science roles this week?"
- "Convert this PDF to Markdown and summarize the tables: https://example.com/report.pdf"
- "OCR this scanned German invoice and pull out the totals."

## Pricing

Pay per result, billed by Apify: jobs from $0.003 each, PDF pages from $0.0003 (OCR pages $0.003). Details on each tool's page:
[Career Site Jobs Scraper](https://apify.com/parsepoint/career-site-jobs-scraper) · [PDF to Markdown & OCR](https://apify.com/parsepoint/pdf-to-markdown-ocr)

## Use as a REST API

Prefer plain HTTP? Both tools are also on RapidAPI, with a free plan:

- [Career Site Jobs API](https://rapidapi.com/maxykgw/api/job-finder16)
- [PDF to Markdown & OCR API](https://rapidapi.com/maxykgw/api/pdf-to-markdown-text-converter-with-ocr)

Or call them on Apify directly with an Apify token; see [`examples/`](examples).

## Links

- Apify: [Career Site Jobs Scraper](https://apify.com/parsepoint/career-site-jobs-scraper) · [PDF to Markdown & OCR](https://apify.com/parsepoint/pdf-to-markdown-ocr)
- Official MCP Registry: `io.github.Max-notcom/career-site-jobs`, `io.github.Max-notcom/pdf-to-markdown-ocr`
