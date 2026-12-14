# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Automated dependency update (2026-12-14):
  - Updated `org.fugerit.java:fj-table-migration-tool` from `1.0.2` to `1.1.0`.
  - Updated `com.teradata.jdbc:terajdbc` from `20.00.00.63` to `20.00.00.65`.
- Automated dependency update (2026-12-07):
  - Updated `org.fugerit.java:fj-table-migration-tool` from `1.0.1` to `1.0.2`.
- Automated dependency update (2026-12-06):
  - Updated `org.fugerit.java:github-issue-export` from `1.2.0` to `1.3.0`.
  - Updated `com.ibm.db2:jcc` from `11.5.9.0` to `12.1.5.0`.
  - Updated `com.microsoft.sqlserver:mssql-jdbc` from `12.8.1.jre8` to `13.6.3.jre8`.
  - Updated `com.mysql:mysql-connector-j` from `8.3.0` to `26.10.0`.
  - Updated `com.oracle.database.jdbc:ojdbc8` from `19.3.0.0` to `23.26.4.0.0`.
  - Updated `com.teradata.jdbc:terajdbc` from `20.00.00.18` to `20.00.00.63`.
  - Updated `org.mariadb.jdbc:mariadb-java-client` from `3.3.3` to `4.0.0`.
  - Updated `org.postgresql:postgresql` from `42.7.2` to `42.7.15`.

## [1.0.0] - 2026-12-06

### Added

- Initial `fugerit-org/jbang-catalog` repository setup (`pom.xml`, `.gitignore`, and GitHub Actions CI workflow validating `jbang-catalog.json` syntax and running `mvn -B validate` on Java 21).
- `fj-table-migration-tool` catalog aliases targeting Maven Central (`org.fugerit.java:fj-table-migration-tool`):
  - `fj-table-migration-tool` (base distribution without bundled JDBC drivers)
  - `fj-table-migration-tool-pg` (`org.postgresql:postgresql:42.7.2`)
  - `fj-table-migration-tool-oracle` (`com.oracle.database.jdbc:ojdbc8:19.3.0.0`)
  - `fj-table-migration-tool-mysql` (`com.mysql:mysql-connector-j:8.3.0`)
  - `fj-table-migration-tool-mariadb` (`org.mariadb.jdbc:mariadb-java-client:3.3.3`)
  - `fj-table-migration-tool-sqlserver` (`com.microsoft.sqlserver:mssql-jdbc:12.8.1.jre8`)
  - `fj-table-migration-tool-db2` (`com.ibm.db2:jcc:11.5.9.0`)
  - `fj-table-migration-tool-teradata` (`com.teradata.jdbc:terajdbc:20.00.00.18`)
- `github-user-exporter` catalog alias targeting `org.fugerit.java:github-user-exporter:1.0.0` with CLI usage examples (including a ready-to-run `fugerit-org/fj-doc` CSV export example) and authentication/rate-limit documentation.
- Organization-wide catalog documentation in `README.md` with a multi-tool Catalog Index, `--help`/`-h` usage examples, ad-hoc driver injection examples, and individual copyable `bash` blocks for every command.

### Changed

- Updated all `fj-table-migration-tool*` aliases from `1.0.0` to `1.0.1`.
