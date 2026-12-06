# `fj-table-migration-tool` (v1.0.1)

[Back to Catalog Index](../../README.md)

A lightweight, JDBC-based command-line utility for migrating database table data across relational databases.

- **Repository:** [fugerit-org/fj-table-migration-tool](https://github.com/fugerit-org/fj-table-migration-tool)
- **Maven Central Artifact:** `org.fugerit.java:fj-table-migration-tool:1.0.1`
- **Runtime Compatibility:** Java 8+ (automatically resolved by JBang)

## Quick Cheat-Sheet

Jump to: [Help & Introspection](#help--introspection) | [Standard Execution](#standard-execution) | [Database-Specific Aliases](#database-specific-aliases) | [Ad-Hoc Driver Injection](#ad-hoc-driver-injection)

| Target | Copy-Paste Command |
| :--- | :--- |
| Help | `jbang fj-table-migration-tool@fugerit-org --help` |
| Base (custom driver) | `jbang --deps <group:artifact:version> fj-table-migration-tool@fugerit-org --config migration.properties` |
| PostgreSQL | `jbang fj-table-migration-tool-pg@fugerit-org --config migration.properties` |
| Oracle | `jbang fj-table-migration-tool-oracle@fugerit-org --config migration.properties` |
| MySQL | `jbang fj-table-migration-tool-mysql@fugerit-org --config migration.properties` |
| MariaDB | `jbang fj-table-migration-tool-mariadb@fugerit-org --config migration.properties` |
| SQL Server | `jbang fj-table-migration-tool-sqlserver@fugerit-org --config migration.properties` |
| IBM Db2 | `jbang fj-table-migration-tool-db2@fugerit-org --config migration.properties` |
| Teradata | `jbang fj-table-migration-tool-teradata@fugerit-org --config migration.properties` |

## Help & Introspection

Display CLI options and usage instructions without connecting to any database:

```bash
jbang fj-table-migration-tool@fugerit-org --help
```

Short form:

```bash
jbang fj-table-migration-tool@fugerit-org -h
```

## Standard Execution

Run the base distribution with your migration configuration file (when supplying a driver via `--deps` or classpath):

```bash
jbang fj-table-migration-tool@fugerit-org --config migration.properties
```

## Database-Specific Aliases

To simplify day-to-day usage, the catalog provides pre-packaged aliases that automatically inject common JDBC drivers onto the classpath alongside `org.fugerit.java:fj-table-migration-tool:1.0.1`:

| Alias | Version | Pre-Bundled JDBC Driver | Description |
| :--- | :--- | :--- | :--- |
| `fj-table-migration-tool` | `1.0.1` | *None (bring your own via `--deps`)* | Base distribution without bundled JDBC drivers |
| `fj-table-migration-tool-pg` | `1.0.1` | `org.postgresql:postgresql:42.7.15` | Pre-packaged with the PostgreSQL JDBC driver |
| `fj-table-migration-tool-oracle` | `1.0.1` | `com.oracle.database.jdbc:ojdbc8:23.26.4.0.0` | Pre-packaged with the Oracle JDBC driver (`ojdbc8`) |
| `fj-table-migration-tool-mysql` | `1.0.1` | `com.mysql:mysql-connector-j:26.10.0` | Pre-packaged with the MySQL Connector/J driver |
| `fj-table-migration-tool-mariadb` | `1.0.1` | `org.mariadb.jdbc:mariadb-java-client:4.0.0` | Pre-packaged with the MariaDB JDBC driver |
| `fj-table-migration-tool-sqlserver` | `1.0.1` | `com.microsoft.sqlserver:mssql-jdbc:13.6.3.jre8` | Pre-packaged with the Microsoft SQL Server JDBC driver |
| `fj-table-migration-tool-db2` | `1.0.1` | `com.ibm.db2:jcc:12.1.5.0` | Pre-packaged with the IBM Db2 JDBC driver |
| `fj-table-migration-tool-teradata` | `1.0.1` | `com.teradata.jdbc:terajdbc:20.00.00.63` | Pre-packaged with the Teradata JDBC driver |

### Preset Execution Examples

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

## Ad-Hoc Driver Injection

Use JBang's `--deps` (or `--cp` for local/proprietary JARs) to inject unbundled drivers, alternate driver versions, or multiple drivers for cross-database migrations.

Inject an unbundled JDBC driver from Maven Central on the fly:

```bash
jbang --deps com.h2database:h2:2.2.224 \
  fj-table-migration-tool@fugerit-org --config migration.properties
```

Cross-database migration with multiple drivers:

```bash
jbang --deps org.postgresql:postgresql:42.7.15,com.mysql:mysql-connector-j:26.10.0 \
  fj-table-migration-tool@fugerit-org --config migration.properties
```

Use a local proprietary JDBC driver JAR:

```bash
jbang --cp /path/to/proprietary-jdbc-driver.jar \
  fj-table-migration-tool@fugerit-org --config migration.properties
```
