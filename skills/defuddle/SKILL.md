---
name: defuddle
description: Extract the main content of a single public HTML page, such as a documentation page, article, or blog post, as clean Markdown with Defuddle CLI. Use when the user wants page text without navigation or other clutter.
license: MIT
compatibility: Requires the Defuddle CLI and network access to the page.
---

# Defuddle

Use Defuddle CLI to extract the readable content of a single HTML page.

Read raw Markdown URLs with the available web tool. Use the Firecrawl skill for crawling, PDFs, or pages that require JavaScript rendering.

Check for `defuddle` on PATH. If it is unavailable, use an available web tool for the same URL or tell the user that Defuddle can be installed with `npm install -g defuddle`.

## Usage

Always use `--md` for markdown output:

```bash
defuddle parse "https://example.com/article" --md
```

Save to file:

```bash
defuddle parse "https://example.com/article" --md -o content.md
```

Extract specific metadata:

```bash
defuddle parse "https://example.com/article" -p title
defuddle parse "https://example.com/article" -p description
defuddle parse "https://example.com/article" -p domain
```

## Output formats

| Flag | Format |
|------|--------|
| `--md` | Markdown (default choice) |
| `--json` | JSON with metadata and content |
| (none) | HTML |
| `-p <name>` | Specific metadata property |

Check that the result contains the requested page content. If extraction is empty or access fails, report the issue and use an available fallback when appropriate. Return the Markdown or the path to the saved file, according to the request.
