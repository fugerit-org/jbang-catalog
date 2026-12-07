# `github-issue-export` (v1.3.0)

[Back to Catalog Index](../../README.md)

Fugerit GitHub Issue Export is a CLI and desktop GUI utility to export issues (and pull requests returned by the GitHub Issues API) from a GitHub repository into formatted Excel spreadsheets (`.xls` or `.xlsx`).

- **Repository:** [fugerit-org/github-issue-export](https://github.com/fugerit-org/github-issue-export)
- **Maven Central Artifact:** `org.fugerit.java:github-issue-export:1.3.0`
- **Main Class:** `org.fugerit.java.github.issue.export.GithubIssueExportMain`
- **Runtime Compatibility:** Java 8+ (automatically resolved by JBang)

## Help & Introspection

Display CLI parameters and usage instructions:

```bash
jbang github-issue-export@fugerit-org --help
```

## Quickstart & Example Executions

> **Note:** By default (`--gui true`), the tool launches its Swing desktop GUI. Pass `--gui 0` (or `--gui false`) to run in headless command-line mode.

Working CLI example — export open issues of `fugerit-org/github-issue-export` to `.xlsx`:

```bash
jbang github-issue-export@fugerit-org \
  --gui 0 \
  --owner fugerit-org \
  --repo github-issue-export \
  --xls-file ./github-issue-export-issues.xlsx
```

Export all issues (`open`, `closed`, or `all`) to legacy `.xls` format with faster export (`--assignee_date_mode skip`):

```bash
jbang github-issue-export@fugerit-org \
  --gui 0 \
  --owner <owner> \
  --repo <repo> \
  --state all \
  --assignee_date_mode skip \
  --xls-file ./issues-report.xls
```

Export issues to `.xlsx` with Italian column headers and a GitHub Personal Access Token (recommended):

```bash
jbang github-issue-export@fugerit-org \
  --gui 0 \
  --owner <owner> \
  --repo <repo> \
  --state all \
  --lang it \
  --github-token "$GITHUB_TOKEN" \
  --xls-file ./issues-report.xlsx
```

Export issues to `.xlsx` and prepend Created Date and Closed Date ISO formula columns (`--calc-time true` or `-ct 1`):

```bash
jbang github-issue-export@fugerit-org \
  --gui 0 \
  --owner <owner> \
  --repo <repo> \
  --state all \
  --calc-time true \
  --xls-file ./issues-report.xlsx
```

Launch the interactive desktop GUI:

```bash
jbang github-issue-export@fugerit-org
```

## CLI Parameters

| Parameter | Required (CLI) | Default | Description |
| :--- | :---: | :--- | :--- |
| `--gui` | No | `true` | Opens the Swing GUI when `true` / `1`; pass `0` or `false` for headless CLI mode |
| `--owner` | Yes | — | GitHub repository owner (user or organization, e.g., `fugerit-org`) |
| `--repo` | Yes | — | GitHub repository name (e.g., `github-issue-export`) |
| `--xls-file` | Yes | — | Output spreadsheet path; `.xlsx` creates OOXML (`.xlsx`), any other extension creates `.xls` |
| `--state` | No | `open` | Filter issue state: `open`, `closed`, or `all` |
| `--limit` | No | `100` | Maximum number of issues fetched per GitHub API page |
| `--lang` | No | System locale / `en` | Report header and date localization (`en` or `it`) |
| `--assignee_date_mode` | No | `all` | Assignee date lookup mode: `all`, `skip`, `cache`, or `skip-closed` (`skip` is fastest) |
| `--calc-time` / `-ct` | No | `false` | Prepends Created Date and Closed Date ISO formula columns when `true` / `1` |
| `--github-token` | No | — | GitHub Personal Access Token sent as a `Bearer` token |
| `--help` | No | — | Print parameter help and exit |

## Running Behind a Proxy

Pass standard JVM HTTPS proxy system properties before the alias (omit `-Dhttps.proxyUser` and `-Dhttps.proxyPassword` if your proxy does not require authentication):

```bash
jbang \
  -Dhttps.proxyHost=${PROXY_HOST} -Dhttps.proxyPort=${PROXY_PORT} -Dhttps.proxyUser=${PROXY_USER} -Dhttps.proxyPassword=${PROXY_PASSWORD} \
  github-issue-export@fugerit-org \
  --gui 0 \
  --owner fugerit-org \
  --repo github-issue-export \
  --xls-file ./github-issue-export-issues.xlsx
```

Alternatively, `github-issue-export` also supports built-in HTTP proxy CLI arguments (`--proxy_host`, `--proxy_port`, `--proxy_user`, `--proxy_pass`):

```bash
jbang github-issue-export@fugerit-org \
  --gui 0 \
  --owner fugerit-org \
  --repo github-issue-export \
  --proxy_host "${PROXY_HOST}" \
  --proxy_port "${PROXY_PORT}" \
  --xls-file ./github-issue-export-issues.xlsx
```

## Authentication & Rate Limits

- Passing a GitHub Personal Access Token via `--github-token` (for example, sourcing it from your `GITHUB_TOKEN` environment variable via `--github-token "$GITHUB_TOKEN"`) is strongly recommended.
- Unauthenticated GitHub REST API requests are limited to **60 requests/hour**, whereas an authenticated token raises the limit to **5,000 requests/hour** and grants access to private repositories.
- When exporting repositories with many assigned issues, setting `--assignee_date_mode skip` (or `cache` / `skip-closed`) avoids per-issue event API calls and significantly reduces API quota consumption.
