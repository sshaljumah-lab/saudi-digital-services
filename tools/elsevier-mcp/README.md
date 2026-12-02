# Elsevier (Scopus / ScienceDirect) MCP server

Gives Claude Code search and lookup access to Scopus and ScienceDirect through
the Elsevier Developer APIs. Registered for this repository in `/.mcp.json`
as the `elsevier` server.

`server.cjs` is a self-contained build of
[kemalabuteliyte/elsevier-mcp](https://github.com/kemalabuteliyte/elsevier-mcp)
at commit `59fbbe8` (MIT licence, see `LICENSE`). It only calls
`https://api.elsevier.com`. Needs Node 18 or newer.

## API key

Get a free key at <https://dev.elsevier.com>. The key is never stored in this
repository.

- **Local Claude Code:** `export ELSEVIER_API_KEY=...` before starting `claude`.
- **Claude Code on the web:** save the key as a network secret for host
  `api.elsevier.com`, header `X-ELS-APIKey`. The proxy adds it to each request,
  so no environment variable is needed.

Optional: `ELSEVIER_INST_TOKEN` (institutional token from Elsevier) and
`ELSEVIER_ENABLE_ALL_TOOLS=true` unlock author/affiliation search, citation
counts, PlumX metrics and full text. Requests from a campus network that
subscribes to Scopus also get institutional access.

## Tools (free key)

| Tool | Use |
|------|-----|
| `scopus_search` | Scopus search with field codes, e.g. `TITLE-ABS-KEY(e-government) AND PUBYEAR > 2015` |
| `abstract_retrieval` | Abstract and metadata by DOI, Scopus ID, EID, PII or PMID |
| `article_retrieval` | ScienceDirect article metadata by DOI, PII or EID |
| `serial_title_search` / `serial_title_retrieval` | Journal lookup by title or ISSN |
| `subject_classifications` | Scopus subject area codes |

## Updating

Rebuild from a reviewed commit of the upstream repository:

```bash
npm ci --ignore-scripts
npx esbuild src/index.ts --bundle --platform=node --target=node18 --format=cjs --outfile=server.cjs
```
