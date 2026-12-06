# `github-user-exporter` (v1.0.0)

[Back to Catalog Index](../../README.md)

Fugerit GitHub User Exporter is a CLI utility to fetch contributors, collaborators, and optionally issue/PR authors and assignees from a GitHub repository, enrich accounts with public profile metadata, and export the dataset to **CSV** or **XLSX**.

- **Repository:** [fugerit-org/github-user-exporter](https://github.com/fugerit-org/github-user-exporter)
- **Maven Central Artifact:** `org.fugerit.java:github-user-exporter:1.0.0`
- **Runtime Compatibility:** Java 21+ (automatically resolved by JBang)

## Help & Introspection

Display CLI options and usage instructions:

```bash
jbang github-user-exporter@fugerit-org --help
```

Short form:

```bash
jbang github-user-exporter@fugerit-org -h
```

## Example Executions

Working example — export contributors of `fugerit-org/fj-doc` to CSV:

```bash
jbang github-user-exporter@fugerit-org \
  --owner fugerit-org \
  --repo fj-doc \
  --format csv \
  --output ./fj-doc-export.csv
```

Export repository contributors to CSV (unauthenticated; subject to the 60 req/hr GitHub API limit):

```bash
jbang github-user-exporter@fugerit-org \
  --owner <owner> \
  --repo <repo> \
  --format csv \
  --output export.csv
```

Export to XLSX with a GitHub Personal Access Token (recommended):

```bash
jbang github-user-exporter@fugerit-org \
  --owner <owner> \
  --repo <repo> \
  --format xlsx \
  --output export.xlsx \
  --token "$GITHUB_TOKEN"
```

Include issue/PR authors and assignees with localized output (`en` | `it`):

```bash
jbang github-user-exporter@fugerit-org \
  -o <owner> \
  -r <repo> \
  -f xlsx \
  -out export.xlsx \
  --include-issues-mode ALL \
  -l it \
  -t "$GITHUB_TOKEN"
```

## Running Behind a Proxy

Pass standard JVM HTTPS proxy system properties before the alias (omit `-Dhttps.proxyUser` and `-Dhttps.proxyPassword` if your proxy does not require authentication):

```bash
jbang \
  -Dhttps.proxyHost=${PROXY_HOST} -Dhttps.proxyPort=${PROXY_PORT} -Dhttps.proxyUser=${PROXY_USER} -Dhttps.proxyPassword=${PROXY_PASSWORD} \
  github-user-exporter@fugerit-org \
  --owner fugerit-org \
  --repo fj-doc \
  --format csv \
  --output ./fj-doc-export.csv
```

## Authentication & Rate Limits

- Passing a GitHub Personal Access Token via `--token` / `-t` (for example, sourcing it from your `GITHUB_TOKEN` environment variable via `--token "$GITHUB_TOKEN"`) is strongly recommended.
- Unauthenticated GitHub REST API requests are limited to **60 requests/hour**, whereas an authenticated token raises the limit to **5,000 requests/hour**, enables **Collaborator** role detection, and grants access to private repositories. Tokens are never logged.
