# fugerit-org JBang Catalog

`fugerit-org/jbang-catalog` is the official, zero-install [JBang](https://www.jbang.dev/) distribution channel for CLI utilities developed by the [Fugerit](https://github.com/fugerit-org) project.

Every tool published in this catalog can be executed directly from Maven Central using the `@fugerit-org` shorthand—no manual downloads, local builds, or classpath setup required:

```bash
jbang <alias>@fugerit-org [args...]
```

### Prerequisites

- [JBang](https://www.jbang.dev/download/) installed on your system.
- **Automatic Java Resolution:** JBang manages the Java runtime automatically. If no compatible JDK is present locally, JBang downloads and configures one on demand.

To list all aliases currently published in this catalog:

```bash
jbang alias list fugerit-org
```

---

## Catalog Index

| Tool Name | Default Alias | Description | Repository Link |
| :--- | :--- | :--- | :--- |
| `fj-table-migration-tool` | `fj-table-migration-tool@fugerit-org` | Metadata-driven JDBC table migration CLI utility (Java 8+ compatible) | [fugerit-org/fj-table-migration-tool](https://github.com/fugerit-org/fj-table-migration-tool) |
| `github-user-exporter` | `github-user-exporter@fugerit-org` | CLI utility to export and analyze GitHub repository contributors, collaborators, and user metadata to CSV/XLSX (Java 21+) | [fugerit-org/github-user-exporter](https://github.com/fugerit-org/github-user-exporter) |

---

## `fj-table-migration-tool` (v1.0.1)

A lightweight, JDBC-based command-line utility for migrating database table data across relational databases.

- **Repository:** [https://github.com/fugerit-org/fj-table-migration-tool](https://github.com/fugerit-org/fj-table-migration-tool)
- **Maven Central Artifact:** `org.fugerit.java:fj-table-migration-tool:1.0.1`
- **Runtime Compatibility:** Java 8+ (automatically resolved by JBang)

### Help & Introspection

Display CLI options and usage instructions without connecting to any database:

```bash
jbang fj-table-migration-tool@fugerit-org --help
```

Short form:

```bash
jbang fj-table-migration-tool@fugerit-org -h
```

### Standard Execution

Run the base distribution with your migration configuration file (when supplying a driver via `--deps` or classpath):

```bash
jbang fj-table-migration-tool@fugerit-org --config migration.properties
```

### Database-Specific Aliases

To simplify day-to-day usage, the catalog provides pre-packaged aliases that automatically inject common JDBC drivers onto the classpath alongside `org.fugerit.java:fj-table-migration-tool:1.0.1`:

| Alias | Version | Pre-Bundled JDBC Driver | Description |
| :--- | :--- | :--- | :--- |
| `fj-table-migration-tool` | `1.0.1` | *None (bring your own via `--deps`)* | Base distribution without bundled JDBC drivers |
| `fj-table-migration-tool-pg` | `1.0.1` | `org.postgresql:postgresql:42.7.2` | Pre-packaged with the PostgreSQL JDBC driver |
| `fj-table-migration-tool-oracle` | `1.0.1` | `com.oracle.database.jdbc:ojdbc8:19.3.0.0` | Pre-packaged with the Oracle JDBC driver (`ojdbc8`) |
| `fj-table-migration-tool-mysql` | `1.0.1` | `com.mysql:mysql-connector-j:8.3.0` | Pre-packaged with the MySQL Connector/J driver |
| `fj-table-migration-tool-mariadb` | `1.0.1` | `org.mariadb.jdbc:mariadb-java-client:3.3.3` | Pre-packaged with the MariaDB JDBC driver |
| `fj-table-migration-tool-sqlserver` | `1.0.1` | `com.microsoft.sqlserver:mssql-jdbc:12.8.1.jre8` | Pre-packaged with the Microsoft SQL Server JDBC driver |
| `fj-table-migration-tool-db2` | `1.0.1` | `com.ibm.db2:jcc:11.5.9.0` | Pre-packaged with the IBM Db2 JDBC driver |
| `fj-table-migration-tool-teradata` | `1.0.1` | `com.teradata.jdbc:terajdbc:20.00.00.18` | Pre-packaged with the Teradata JDBC driver |

#### Preset Execution Examples

Run with the PostgreSQL driver pre-wired:

```bash
jbang fj-table-migration-tool-pg@fugerit-org --config migration.properties
```

Run with the Oracle driver pre-wired:

```bash
jbang fj-table-migration-tool-oracle@fugerit-org --config migration.properties
```

Run with the MySQL driver pre-wired:

```bash
jbang fj-table-migration-tool-mysql@fugerit-org --config migration.properties
```

Run with the MariaDB driver pre-wired:

```bash
jbang fj-table-migration-tool-mariadb@fugerit-org --config migration.properties
```

Run with the Microsoft SQL Server driver pre-wired:

```bash
jbang fj-table-migration-tool-sqlserver@fugerit-org --config migration.properties
```

Run with the IBM Db2 driver pre-wired:

```bash
jbang fj-table-migration-tool-db2@fugerit-org --config migration.properties
```

Run with the Teradata driver pre-wired:

```bash
jbang fj-table-migration-tool-teradata@fugerit-org --config migration.properties
```

### Ad-Hoc Driver Injection

Use JBang's `--deps` (or `--cp` for local/proprietary JARs) to inject unbundled drivers, alternate driver versions, or multiple drivers for cross-database migrations.

Inject an unbundled JDBC driver from Maven Central on the fly:

```bash
jbang --deps com.h2database:h2:2.2.224 \
  fj-table-migration-tool@fugerit-org --config migration.properties
```

Cross-database migration with multiple drivers:

```bash
jbang --deps org.postgresql:postgresql:42.7.2,com.mysql:mysql-connector-j:8.3.0 \
  fj-table-migration-tool@fugerit-org --config migration.properties
```

Use a local proprietary JDBC driver JAR:

```bash
jbang --cp /path/to/proprietary-jdbc-driver.jar \
  fj-table-migration-tool@fugerit-org --config migration.properties
```

---

## `github-user-exporter` (v1.0.0)

Fugerit GitHub User Exporter is a CLI utility to fetch contributors, collaborators, and optionally issue/PR authors and assignees from a GitHub repository, enrich accounts with public profile metadata, and export the dataset to **CSV** or **XLSX**.

- **Repository:** [https://github.com/fugerit-org/github-user-exporter](https://github.com/fugerit-org/github-user-exporter)
- **Maven Central Artifact:** `org.fugerit.java:github-user-exporter:1.0.0`
- **Runtime Compatibility:** Java 21+ (automatically resolved by JBang)

### Help & Introspection

Display CLI options and usage instructions:

```bash
jbang github-user-exporter@fugerit-org --help
```

Short form:

```bash
jbang github-user-exporter@fugerit-org -h
```

### Example Executions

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

### Running Behind a Proxy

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

### Authentication & Rate Limits

- Passing a GitHub Personal Access Token via `--token` / `-t` (for example, sourcing it from your `GITHUB_TOKEN` environment variable via `--token "$GITHUB_TOKEN"`) is strongly recommended.
- Unauthenticated GitHub REST API requests are limited to **60 requests/hour**, whereas an authenticated token raises the limit to **5,000 requests/hour**, enables **Collaborator** role detection, and grants access to private repositories. Tokens are never logged.

---

## Future Tools

This repository is structured as a unified organization catalog for the broader Fugerit ecosystem. Additional CLI utilities—such as tools from [`fj-doc`](https://github.com/fugerit-org/fj-doc), [`fj-daogen`](https://github.com/fugerit-org/fj-daogen), and future Fugerit developer utilities—will be published here under the same `@fugerit-org` shorthand as they become available.
