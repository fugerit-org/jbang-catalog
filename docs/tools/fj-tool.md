# `fj-tool` (v8.7.3)

[Back to Catalog Index](../../README.md)

`fj-tool` (part of the [`fj-lib`](https://github.com/fugerit-org/fj-lib) suite) is a modular CLI utility and handler dispatcher built around [`org.fugerit.java.tool.Launcher`](https://github.com/fugerit-org/fj-lib/blob/main/fj-tool/src/main/java/org/fugerit/java/tool/Launcher.java). It exposes multiple Fugerit helper utilities—covering character encoding fixes, fixed-width file parsing/conversion, SQL query export, SMTP mail sending, and logger diagnostics—through a single entry point.

- **Repository:** [fugerit-org/fj-lib (`fj-tool`)](https://github.com/fugerit-org/fj-lib/tree/main/fj-tool)
- **Maven Central Artifact:** `org.fugerit.java:fj-tool:8.7.3`
- **Main Class:** `org.fugerit.java.tool.Launcher`
- **Runtime Compatibility:** Java 8+ (automatically resolved by JBang)

## Invocation Syntax

`Launcher` parses `--key value` arguments and dispatches execution to the handler selected via `--tool`:

```bash
jbang fj-tool@fugerit-org --tool <handler-name> [handler-options...]
```

Global launcher options:

| Option | Description |
| :--- | :--- |
| `--tool <name>` | Name of the registered `ToolHandler` to execute |
| `--help` | Print launcher quickstart, valid handler names, and handler-specific help (when combined with `--tool`) |
| `--verbose` | Enable verbose launcher output |

## Help & Introspection

Print the launcher quickstart and list all registered handlers:

```bash
jbang fj-tool@fugerit-org --help
```

Running without arguments displays the same quickstart overview:

```bash
jbang fj-tool@fugerit-org
```

Display handler-specific usage help (supported by handlers that ship help descriptors, such as `charset-correct` and `fixed-config-extract`):

```bash
jbang fj-tool@fugerit-org --tool charset-correct --help
```

```bash
jbang fj-tool@fugerit-org --tool fixed-config-extract --help
```

## Built-in Handlers

| Handler (`--tool`) | Implementing Class | Purpose |
| :--- | :--- | :--- |
| `charset-correct` | `org.fugerit.java.tool.encoding.CharsetCorrect` | Fix file character encoding for a single file or recursively across a folder |
| `fixed-config-extract` | `org.fugerit.java.tool.fixed.ExtractFixedConfigHandler` | Extract fixed-width file XML field configuration from an `.xlsx` spreadsheet |
| `fixed-to-xls` | `org.fugerit.java.tool.fixed.FixedToExcel` | Convert a fixed-width text file into an `.xls` spreadsheet using an XML descriptor |
| `export-query` | `org.fugerit.java.tool.sql.ExportQuery` | Execute a SQL query via JDBC and export the result set to an HTML table |
| `send-mail` | `org.fugerit.java.tool.mail.SendMail` | Send a plain-text or HTML email via SMTP (supports `--test true` dry-run mode) |
| `logger-test` | `org.fugerit.java.tool.test.LoggerTest` | Emit sample `ERROR`, `WARN`, `INFO`, and `DEBUG` log messages to verify logging |

## Handler Examples

### `logger-test` — Smoke-test launcher & logging

```bash
jbang fj-tool@fugerit-org --tool logger-test
```

### `charset-correct` — Normalize file character encoding

Test encoding conversion on a single file without overwriting the original:

```bash
jbang fj-tool@fugerit-org \
  --tool charset-correct \
  --input-file ./LegacyFile.java \
  --output-file ./LegacyFile-utf8.java \
  --report-file ./charset-report.txt
```

Recursively convert matching files in a directory (overwrites files in place):

```bash
jbang fj-tool@fugerit-org \
  --tool charset-correct \
  --folder-recurse ./src \
  --folder-filter ".*\.java$" \
  --report-file ./charset-report.txt
```

### `fixed-config-extract` — Extract fixed-width XML config from Excel

Reads field names (column 1) and field lengths (column 2) from an `.xlsx` file and generates a fixed-field XML configuration:

```bash
jbang fj-tool@fugerit-org \
  --tool fixed-config-extract \
  --input-file ./layout.xlsx \
  --output-xml ./fixed-config.xml
```

### `fixed-to-xls` — Convert a fixed-width file to Excel

```bash
jbang fj-tool@fugerit-org \
  --tool fixed-to-xls \
  --input-file ./records.txt \
  --input-config ./fixed-config.xml \
  --config-id default \
  --output-xls ./records.xls
```

### `send-mail` — Send (or dry-run test) an SMTP message

```bash
jbang fj-tool@fugerit-org \
  --tool send-mail \
  --mail.smpt.host smtp.example.org \
  --from noreply@example.org \
  --to recipient@example.org \
  --subject "Test notification" \
  --body "Hello from fj-tool" \
  --type text/plain \
  --test true
```

## Ad-Hoc Classpath Injection

Use JBang's `--deps` (for Maven Central artifacts) or `--cp` (for local JARs or custom configuration/classpath resources) when a handler requires extra runtime dependencies—such as a JDBC driver for `export-query`:

Inject a JDBC driver from Maven Central on the fly for `export-query`:

```bash
jbang --deps org.postgresql:postgresql:42.7.2 \
  fj-tool@fugerit-org \
  --tool export-query \
  --jdbc-drv org.postgresql.Driver \
  --jdbc-url jdbc:postgresql://localhost:5432/mydb \
  --jdbc-usr myuser \
  --jdbc-pwd mypassword \
  --query "SELECT * FROM my_table" \
  --output ./query-result.html
```

Supply a local/proprietary JAR or custom classpath resources via `--cp`:

```bash
jbang --cp /path/to/custom-driver-or-resources.jar \
  fj-tool@fugerit-org \
  --tool <handler-name> [handler-options...]
```
