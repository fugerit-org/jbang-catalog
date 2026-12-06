# fugerit-org JBang Catalog

[![Keep a Changelog v1.1.0 badge](https://img.shields.io/badge/changelog-Keep%20a%20Changelog%20v1.1.0-%23E05735)](https://github.com/fugerit-org/github-user-exporter/blob/master/CHANGELOG.md)
[![Fugerit JBang Catalog](https://img.shields.io/badge/jbang%20catalog-fugerit--org-0052cc?logo=jbang&logoColor=white)](https://jbang.fugerit.org)
[![license](https://img.shields.io/badge/License-Apache%20License%202.0-teal.svg)](https://opensource.org/licenses/Apache-2.0)

`fugerit-org/jbang-catalog` is the official, zero-install [JBang](https://www.jbang.dev/) distribution channel for CLI utilities developed by the [Fugerit](https://github.com/fugerit-org) project.

Every tool published in this catalog can be executed directly from Maven Central using the `@fugerit-org` shorthand—no manual downloads, local builds, or classpath setup required:

```bash
jbang <alias>@fugerit-org [args...]
```

## Prerequisites

- [JBang](https://www.jbang.dev/download/) installed on your system.
- **Automatic Java Resolution:** JBang manages the Java runtime automatically. If no compatible JDK is present locally, JBang downloads and configures one on demand.

## Quickstart

```bash
jbang alias list fugerit-org
jbang fj-table-migration-tool@fugerit-org --help
```

> [!TIP]
> **Refreshing a stale catalog or tool version:** JBang caches remote catalog files and resolved artifacts locally. To clear the cache and reload the latest `fugerit-org` catalog definitions, run:
> ```bash
> jbang cache clear
> jbang catalog update
> jbang --fresh alias list fugerit-org
> ```
> You can also pass `--fresh` to any single invocation (e.g., `jbang --fresh <alias>@fugerit-org --help`) to bypass cached resources without clearing the entire cache.

## Catalog Index

| Tool Name | Default Alias | Version | Min Java | Description | Docs / Source |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `fj-table-migration-tool` | `fj-table-migration-tool@fugerit-org` | `1.0.1` | Java 8+ | Metadata-driven JDBC database table migration CLI utility with pre-packaged database presets | [Guide](docs/tools/fj-table-migration-tool.md) · [GitHub](https://github.com/fugerit-org/fj-table-migration-tool) |
| `fj-tool` | `fj-tool@fugerit-org` | `8.7.3` | Java 8+ | Modular CLI tool dispatcher for Fugerit helper handlers with dedicated handler shortcut aliases | [Guide](docs/tools/fj-tool.md) · [GitHub](https://github.com/fugerit-org/fj-lib/tree/main/fj-tool) |
| `github-issue-export` | `github-issue-export@fugerit-org` | `1.3.0` | Java 8+ | CLI and GUI utility to export GitHub repository issues and pull requests to Excel (`.xls`/`.xlsx`) | [Guide](docs/tools/github-issue-export.md) · [GitHub](https://github.com/fugerit-org/github-issue-export) |
| `github-user-exporter` | `github-user-exporter@fugerit-org` | `1.0.0` | Java 21+ | CLI utility to export GitHub repository contributors, collaborators, and user metadata to CSV/XLSX | [Guide](docs/tools/github-user-exporter.md) · [GitHub](https://github.com/fugerit-org/github-user-exporter) |

## Future Tools

This repository is structured as a unified organization catalog for the broader Fugerit ecosystem. Additional CLI utilities—such as tools from [`fj-doc`](https://github.com/fugerit-org/fj-doc), [`fj-daogen`](https://github.com/fugerit-org/fj-daogen), and future Fugerit developer utilities—will be published here under the same `@fugerit-org` shorthand as they become available. See [CHANGELOG.md](CHANGELOG.md) for release history.
