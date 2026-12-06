# `fj-tool` (v8.7.3)

[Back to Catalog Index](../../README.md)

`fj-tool` (part of the [`fj-lib`](https://github.com/fugerit-org/fj-lib) suite) is a modular CLI utility and handler dispatcher built around [`org.fugerit.java.tool.Launcher`](https://github.com/fugerit-org/fj-lib/blob/main/fj-tool/src/main/java/org/fugerit/java/tool/Launcher.java). It exposes multiple Fugerit helper utilities—covering character encoding fixes, fixed-width file parsing/conversion, SQL query export, SMTP mail sending, and logger diagnostics—through a single entry point or via dedicated JBang shortcut aliases.

- **Repository:** [fugerit-org/fj-lib (`fj-tool`)](https://github.com/fugerit-org/fj-lib/tree/main/fj-tool)
- **Maven Central Artifact:** `org.fugerit.java:fj-tool:8.7.3`
- **Main Class:** `org.fugerit.java.tool.Launcher`
- **Runtime Compatibility:** Java 8+ (automatically resolved by JBang)

## Quick Cheat-Sheet

Jump to: [Invocation Syntax](#invocation-syntax) | [Help & Introspection](#help--introspection) | [Handler Shortcut Aliases](#handler-shortcut-aliases) | [Handler Examples](#handler-examples) | [Ad-Hoc Classpath Injection](#ad-hoc-classpath-injection)

| Target | Copy-Paste Command |
| :--- | :--- |
| Dispatcher Help | `jbang fj-tool@fugerit-org --help` |
| Generic Dispatch | `jbang fj-tool@fugerit-org --tool <handler-name> [handler-options...]` |
| Charset Fixer | `jbang fj-tool-charset-correct@fugerit-org --help` |
| Fixed Config Extractor | `jbang fj-tool-fixed-config-extract@fugerit-org --help` |
| Fixed-Width to Excel | `jbang fj-tool-fixed-to-xls@fugerit-org --input-file ./records.txt --input-config ./fixed-config.xml --config-id default --output-xls ./records.xls` |
| SQL Query Export | `jbang --deps <jdbc-driver-gav> fj-tool-export-query@fugerit-org --jdbc-drv <driver> --jdbc-url <url> --jdbc-usr <user> --jdbc-pwd <pwd> --query "<sql>" --output ./result.html` |
| SMTP Mail Sender | `jbang fj-tool-send-mail@fugerit-org --mail.smpt.host <host> --from <from> --to <to> --subject "<subject>" --body "<body>" --test true` |
| Logger Diagnostics | `jbang fj-tool-logger-test@fugerit-org` |

## Invocation Syntax

`Launcher` parses `--key value` arguments and dispatches execution to the handler selected via `--tool`:

```bash
jbang fj-tool@fugerit-org --tool <handler-name> [handler-options...]
```

For convenience, each built-in handler is also published as a dedicated `fj-tool-<handler>@fugerit-org` alias that pre-configures `--tool <handler>` via JBang's `arguments` property, so you can pass handler options directly:

```bash
jbang fj-tool-<handler>@fugerit-org [handler-options...]
```

Global launcher options:

| Option | Description |
| :--- | :--- |
| `--tool <name>` | Name of the registered `ToolHandler` to execute (automatically pre-filled when using a `fj-tool-<handler>` alias) |
| `--help` | Print launcher quickstart, valid handler names, and handler-specific help (when combined with `--tool` or a shortcut alias) |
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
jbang fj-tool-charset-correct@fugerit-org --help
```

```bash
jbang fj-tool-fixed-config-extract@fugerit-org --help
```

## Handler Shortcut Aliases

To avoid repeating `--tool <handler>` on every command, the catalog provides dedicated shortcut aliases backed by `org.fugerit.java:fj-tool:8.7.3`:

| Alias | Version | Pre-Configured Handler (`--tool`) | Implementing Class | Description |
| :--- | :--- | :--- | :--- | :--- |
| `fj-tool` | `8.7.3` | *None (pass `--tool <name>`)* | `org.fugerit.java.tool.Launcher` | Base dispatcher entry point |
| `fj-tool-charset-correct` | `8.7.3` | `charset-correct` | `org.fugerit.java.tool.encoding.CharsetCorrect` | Fix file character encoding for a single file or recursively across folders |
| `fj-tool-fixed-config-extract` | `8.7.3` | `fixed-config-extract` | `org.fugerit.java.tool.fixed.ExtractFixedConfigHandler` | Extract fixed-width file XML field configuration from an `.xlsx` spreadsheet |
| `fj-tool-fixed-to-xls` | `8.7.3` | `fixed-to-xls` | `org.fugerit.java.tool.fixed.FixedToExcel` | Convert a fixed-width text file into an `.xls` spreadsheet using an XML descriptor |
| `fj-tool-export-query` | `8.7.3` | `export-query` | `org.fugerit.java.tool.sql.ExportQuery` | Execute a SQL query via JDBC and export the result set to an HTML table |
| `fj-tool-send-mail` | `8.7.3` | `send-mail` | `org.fugerit.java.tool.mail.SendMail` | Send a plain-text or HTML email via SMTP (supports `--test true` dry-run mode) |
| `fj-tool-logger-test` | `8.7.3` | `logger-test` | `org.fugerit.java.tool.test.LoggerTest` | Emit sample `ERROR`, `WARN`, `INFO`, and `DEBUG` log messages to verify logging |

## Handler Examples

### `fj-tool-logger-test` — Smoke-test launcher & logging

```bash
jbang fj-tool-logger-test@fugerit-org
```

### `fj-tool-charset-correct` — Normalize file character encoding

Test encoding conversion on a single file without overwriting the original:

```bash
jbang fj-tool-charset-correct@fugerit-org \
  --input-file ./LegacyFile.java \
  --output-file ./LegacyFile-utf8.java \
  --report-file ./charset-report.txt
```

Recursively convert matching files in a directory (overwrites files in place):

```bash
jbang fj-tool-charset-correct@fugerit-org \
  --folder-recurse ./src \
  --folder-filter ".*\.java$" \
  --report-file ./charset-report.txt
```

### `fj-tool-fixed-config-extract` — Extract fixed-width XML config from Excel

Reads field names (column 1) and field lengths (column 2) from an `.xlsx` file and generates a fixed-field XML configuration:

```bash
jbang fj-tool-fixed-config-extract@fugerit-org \
  --input-file ./layout.xlsx \
  --output-xml ./fixed-config.xml
```

### `fj-tool-fixed-to-xls` — Convert a fixed-width file to Excel

```bash
jbang fj-tool-fixed-to-xls@fugerit-org \
  --input-file ./records.txt \
  --input-config ./fixed-config.xml \
  --config-id default \
  --output-xls ./records.xls
```

### `fj-tool-send-mail` — Send (or dry-run test) an SMTP message

```bash
jbang fj-tool-send-mail@fugerit-org \
  --mail.smpt.host smtp.example.org \
  --from noreply@example.org \
  --to recipient@example.org \
  --subject "Test notification" \
  --body "Hello from fj-tool" \
  --type text/plain \
  --test true
```

## Ad-Hoc Classpath Injection

Use JBang's `--deps` (for Maven Central artifacts) or `--cp` (for local JARs or custom configuration/classpath resources) when a handler requires extra runtime dependencies—such as a JDBC driver for `fj-tool-export-query`:

Inject a JDBC driver from Maven Central on the fly for `fj-tool-export-query`:

```bash
jbang --deps org.postgresql:postgresql:42.7.15 \
  fj-tool-export-query@fugerit-org \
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
