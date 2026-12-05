# fugerit-org JBang Catalog

Central [JBang](https://www.jbang.dev/) catalog repository for the `fugerit-org` GitHub organization.

This catalog enables running `fugerit-org` CLI tools directly from Maven Central using the `@fugerit-org` shorthand—no manual downloads, builds, or classpath setup required.

## Prerequisites

- [JBang](https://www.jbang.dev/download/) installed on your system.
- **Java Runtime:** JBang handles Java runtime resolution automatically—if no compatible JDK is installed locally, JBang will download and manage one for you (`fj-table-migration-tool` is Java 8+ compatible).

## Available Aliases

All `fj-table-migration-tool` aliases resolve the artifact `org.fugerit.java:fj-table-migration-tool:1.0.0` from Maven Central.

| Alias | Tool / Artifact | Version | Injected Dependencies | Description |
| :--- | :--- | :--- | :--- | :--- |
| `fj-table-migration-tool` | `org.fugerit.java:fj-table-migration-tool` | `1.0.0` | *None (bring your own via `--deps`)* | Base distribution without bundled JDBC drivers |
| `fj-table-migration-tool-pg` | `org.fugerit.java:fj-table-migration-tool` | `1.0.0` | `org.postgresql:postgresql:42.7.2` | Pre-packaged with the PostgreSQL JDBC driver |
| `fj-table-migration-tool-oracle` | `org.fugerit.java:fj-table-migration-tool` | `1.0.0` | `com.oracle.database.jdbc:ojdbc8:19.3.0.0` | Pre-packaged with the Oracle JDBC driver (`ojdbc8`) |
| `fj-table-migration-tool-mysql` | `org.fugerit.java:fj-table-migration-tool` | `1.0.0` | `com.mysql:mysql-connector-j:8.3.0` | Pre-packaged with the MySQL Connector/J driver |

## Usage

Run any alias directly using the `@fugerit-org` catalog shorthand:

```bash
# Pre-packaged PostgreSQL run
jbang fj-table-migration-tool-pg@fugerit-org --config migration.properties

# Pre-packaged Oracle run
jbang fj-table-migration-tool-oracle@fugerit-org --config migration.properties

# Pre-packaged MySQL run
jbang fj-table-migration-tool-mysql@fugerit-org --config migration.properties

# Base run with a custom on-the-fly driver
jbang --deps org.mariadb.jdbc:mariadb-java-client:3.3.3 fj-table-migration-tool@fugerit-org --config migration.properties
```

### Cross-Database Migrations

When migrating between two different database engines (for example, Oracle to PostgreSQL), you can either start from a pre-packaged alias and add the second driver via `--deps`, or pass both drivers to the base alias:

```bash
# Base alias with multiple custom JDBC drivers
jbang --deps org.postgresql:postgresql:42.7.2,com.mysql:mysql-connector-j:8.3.0 \
  fj-table-migration-tool@fugerit-org --config migration.properties
```

### Inspecting the Catalog

You can list all aliases published by this catalog directly via JBang:

```bash
jbang alias list fugerit-org
```
