#!/usr/bin/env python3
"""Check Maven Central for newer releases of JBang catalog artifacts and sync repository files.

This script inspects all Maven coordinates configured in ``jbang-catalog.json``
(both ``script-ref`` tools and bundled ``dependencies``), queries Maven Central
``maven-metadata.xml`` for newer stable GA versions, and when updates are found:

1. Updates ``jbang-catalog.json`` (coordinates and embedded version mentions in alias descriptions).
2. Updates version references in ``README.md`` and ``docs/tools/*.md``.
3. Updates (or initializes) ``CHANGELOG.md`` following Keep a Changelog v1.1.0.
4. Optionally writes a Markdown PR description to ``--pr-body-file``.

Fail-safe behavior:
- Network errors, HTTP errors, timeouts, or malformed Maven metadata for any or all
  artifacts are logged as warnings and skipped so the workflow exits cleanly (0)
  without creating empty or broken PRs.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

MAVEN_CENTRAL_BASE = "https://repo1.maven.org/maven2"
USER_AGENT = "fugerit-org-jbang-catalog-updater/1.0 (+https://github.com/fugerit-org/jbang-catalog)"

GAV_PATTERN = re.compile(
    r"^(?P<group>[A-Za-z0-9_.-]+)"
    r":(?P<artifact>[A-Za-z0-9_.-]+)"
    r":(?P<version>[^:@]+)"
    r"(?P<rest>(?::[^@]+)?(?:@[A-Za-z0-9_.-]+)?)$"
)

PRERELEASE_PATTERN = re.compile(
    r"(?:^|[-_.])("
    r"snapshot|alpha|a\d+|beta|b\d+|rc\d*|cr\d*|m\d+|milestone\d*|"
    r"preview\d*|pr\d*|ea\d*|dev\d*|nightly|canary|special(?:[_-]?\d+)?"
    r")(?:$|[-_.])",
    re.IGNORECASE,
)

JRE_SUFFIX_PATTERN = re.compile(r"(\.(?:jre|jdk)\d+)$", re.IGNORECASE)
PURE_NUMERIC_VERSION_PATTERN = re.compile(r"^\d+(?:\.\d+)*$")

DYNAMIC_VERSIONS = {"LATEST", "RELEASE"}

DEFAULT_CHANGELOG_HEADER = """# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
"""


@dataclass(frozen=True)
class MavenCoordinate:
    group_id: str
    artifact_id: str
    version: str
    rest: str = ""

    @property
    def ga(self) -> str:
        return f"{self.group_id}:{self.artifact_id}"

    def with_version(self, new_version: str) -> str:
        return f"{self.group_id}:{self.artifact_id}:{new_version}{self.rest}"


@dataclass(frozen=True)
class ArtifactUpdate:
    group_id: str
    artifact_id: str
    old_version: str
    new_version: str
    is_tool: bool

    @property
    def ga(self) -> str:
        return f"{self.group_id}:{self.artifact_id}"


def log_warning(message: str) -> None:
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::warning::{message}", file=sys.stderr)
    else:
        print(f"WARNING: {message}", file=sys.stderr)


def parse_coordinate(raw: str) -> Optional[MavenCoordinate]:
    """Parse a JBang Maven GAV string, returning None for non-Maven refs or dynamic versions."""
    if not isinstance(raw, str):
        return None
    stripped = raw.strip()
    if not stripped or "://" in stripped or stripped.startswith((".", "/")):
        return None
    match = GAV_PATTERN.match(stripped)
    if not match:
        return None
    version = match.group("version")
    if version.upper() in DYNAMIC_VERSIONS or any(ch in version for ch in "[](),"):
        return None
    return MavenCoordinate(
        group_id=match.group("group"),
        artifact_id=match.group("artifact"),
        version=version,
        rest=match.group("rest") or "",
    )


def split_jre_suffix(version: str) -> Tuple[str, str]:
    """Separate trailing .jreN / .jdkN variant suffix (e.g., 12.8.1.jre8 -> ('12.8.1', '.jre8'))."""
    match = JRE_SUFFIX_PATTERN.search(version)
    if match:
        return version[: match.start()], match.group(1)
    return version, ""


def is_prerelease(version: str) -> bool:
    return bool(PRERELEASE_PATTERN.search(version))


def compare_numeric_versions(v1: str, v2: str) -> int:
    """Compare two dot-separated numeric versions; returns >0 if v1 > v2, 0 if equal, <0 if v1 < v2."""
    p1 = [int(part) for part in v1.split(".")]
    p2 = [int(part) for part in v2.split(".")]
    max_len = max(len(p1), len(p2))
    p1.extend([0] * (max_len - len(p1)))
    p2.extend([0] * (max_len - len(p2)))
    return (p1 > p2) - (p1 < p2)


def fetch_maven_versions(
    group_id: str,
    artifact_id: str,
    timeout: int = 15,
    retries: int = 2,
) -> Optional[List[str]]:
    """Fetch available versions from Maven Central maven-metadata.xml."""
    group_path = group_id.replace(".", "/")
    url = f"{MAVEN_CENTRAL_BASE}/{group_path}/{artifact_id}/maven-metadata.xml"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})

    last_error: Optional[Exception] = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                data = response.read()
            root = ET.fromstring(data)
            versions = [
                el.text.strip()
                for el in root.findall("./versioning/versions/version")
                if el.text and el.text.strip()
            ]
            if not versions:
                for tag in ("release", "latest"):
                    text = root.findtext(f"./versioning/{tag}")
                    if text and text.strip():
                        versions.append(text.strip())
            return versions
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code == 404:
                break
        except (urllib.error.URLError, TimeoutError, ET.ParseError, OSError) as exc:
            last_error = exc

        if attempt < retries:
            time.sleep(attempt + 1)

    log_warning(f"Failed to fetch Maven Central metadata for {group_id}:{artifact_id} ({url}): {last_error}")
    return None


def find_newer_version(current_version: str, available_versions: Sequence[str]) -> Optional[str]:
    """Select the highest stable GA version strictly newer than current_version.

    Preserves JRE/JDK variant suffixes (such as ``.jre8`` on ``mssql-jdbc``) and
    ignores pre-releases, snapshots, previews, and vendor special builds.
    """
    current_base, current_suffix = split_jre_suffix(current_version)
    if not PURE_NUMERIC_VERSION_PATTERN.match(current_base):
        return None

    best_version: Optional[str] = None
    best_base: str = current_base

    for candidate in available_versions:
        if is_prerelease(candidate):
            continue
        cand_base, cand_suffix = split_jre_suffix(candidate)
        if cand_suffix.lower() != current_suffix.lower():
            continue
        if not PURE_NUMERIC_VERSION_PATTERN.match(cand_base):
            continue
        if compare_numeric_versions(cand_base, best_base) > 0:
            best_base = cand_base
            best_version = candidate

    return best_version


def replace_whole_version(text: str, old_version: str, new_version: str) -> str:
    pattern = re.compile(rf"(?<![0-9A-Za-z._-]){re.escape(old_version)}(?![0-9A-Za-z._-])")
    return pattern.sub(lambda _: new_version, text)


def update_catalog(
    catalog_data: dict,
    updates_by_key: Dict[Tuple[str, str, str], str],
) -> bool:
    """Apply version updates to the parsed jbang-catalog.json structure in place."""
    changed = False
    aliases = catalog_data.get("aliases", {})
    if not isinstance(aliases, dict):
        return False

    for alias_cfg in aliases.values():
        if not isinstance(alias_cfg, dict):
            continue

        alias_version_changes: List[Tuple[str, str]] = []

        script_ref = alias_cfg.get("script-ref")
        if isinstance(script_ref, str):
            coord = parse_coordinate(script_ref)
            if coord:
                key = (coord.group_id, coord.artifact_id, coord.version)
                if key in updates_by_key:
                    new_ver = updates_by_key[key]
                    alias_cfg["script-ref"] = coord.with_version(new_ver)
                    alias_version_changes.append((coord.version, new_ver))
                    changed = True

        deps = alias_cfg.get("dependencies")
        if isinstance(deps, list):
            new_deps: List[str] = []
            for dep in deps:
                if isinstance(dep, str):
                    coord = parse_coordinate(dep)
                    if coord:
                        key = (coord.group_id, coord.artifact_id, coord.version)
                        if key in updates_by_key:
                            new_ver = updates_by_key[key]
                            new_deps.append(coord.with_version(new_ver))
                            alias_version_changes.append((coord.version, new_ver))
                            changed = True
                            continue
                new_deps.append(dep)
            alias_cfg["dependencies"] = new_deps

        description = alias_cfg.get("description")
        if isinstance(description, str) and alias_version_changes:
            updated_desc = description
            for old_ver, new_ver in alias_version_changes:
                updated_desc = replace_whole_version(updated_desc, old_ver, new_ver)
            if updated_desc != description:
                alias_cfg["description"] = updated_desc
                changed = True

    return changed


def update_markdown_text(
    content: str,
    updates: Sequence[ArtifactUpdate],
    tool_aliases: Dict[Tuple[str, str, str], Set[str]],
) -> str:
    """Update version references in README.md or docs/tools/*.md safely."""
    updated = content

    for upd in updates:
        # 1. Exact Maven GAV coordinates: group:artifact:old_version
        gav_re = re.compile(
            rf"(?<![A-Za-z0-9_.-]){re.escape(upd.group_id)}:{re.escape(upd.artifact_id)}"
            rf":{re.escape(upd.old_version)}(?![0-9A-Za-z._-])"
        )
        updated = gav_re.sub(
            lambda _, u=upd: f"{u.group_id}:{u.artifact_id}:{u.new_version}",
            updated,
        )

        # 2. Tool heading or inline artifact version tags: `# `tool` (v1.0.1)` or `` `tool` (v1.0.1) ``
        label_re = re.compile(
            rf"((?:^#+\s+`?|`)({re.escape(upd.artifact_id)})`?\s+\(v){re.escape(upd.old_version)}(\))",
            re.MULTILINE,
        )
        updated = label_re.sub(lambda m, u=upd: f"{m.group(1)}{u.new_version}{m.group(3)}", updated)

        # 3. Markdown table rows for aliases referencing this updated tool
        aliases = tool_aliases.get((upd.group_id, upd.artifact_id, upd.old_version), set())
        if aliases:
            lines = updated.splitlines(keepends=True)
            new_lines: List[str] = []
            alias_patterns = [
                re.compile(rf"^\|\s*`?{re.escape(alias)}`?\s*\|")
                for alias in aliases
            ]
            version_cell_re = re.compile(
                rf"(\|\s*`?v?){re.escape(upd.old_version)}(`?\s*)(?=\|)"
            )
            for line in lines:
                if line.lstrip().startswith("|") and any(p.match(line.lstrip()) for p in alias_patterns):
                    line = version_cell_re.sub(
                        lambda m, u=upd: f"{m.group(1)}{u.new_version}{m.group(2)}",
                        line,
                    )
                new_lines.append(line)
            updated = "".join(new_lines)

    return updated


def sync_documentation(
    readme_path: Path,
    docs_dir: Path,
    updates: Sequence[ArtifactUpdate],
    tool_aliases: Dict[Tuple[str, str, str], Set[str]],
    dry_run: bool,
) -> List[Path]:
    """Sync version references across README.md and docs/tools/*.md."""
    targets: List[Path] = []
    if readme_path.is_file():
        targets.append(readme_path)
    if docs_dir.is_dir():
        targets.extend(sorted(docs_dir.glob("*.md")))

    modified: List[Path] = []
    for path in targets:
        original = path.read_text(encoding="utf-8")
        updated = update_markdown_text(original, updates, tool_aliases)
        if updated != original:
            modified.append(path)
            if not dry_run:
                path.write_text(updated, encoding="utf-8")
    return modified


def update_changelog_content(content: str, updates: Sequence[ArtifactUpdate], date_str: str) -> str:
    """Insert dependency update entries under `## [Unreleased]` -> `### Changed`."""
    bullet_lines = [f"- Automated dependency update ({date_str}):"]
    for upd in updates:
        bullet_lines.append(f"  - Updated `{upd.ga}` from `{upd.old_version}` to `{upd.new_version}`.")
    entry_block = "\n".join(bullet_lines)

    base = content if content.strip() else DEFAULT_CHANGELOG_HEADER
    if not base.endswith("\n"):
        base += "\n"

    unreleased_re = re.compile(r"^## \[Unreleased\][ \t]*$", re.MULTILINE)
    unreleased_match = unreleased_re.search(base)

    if not unreleased_match:
        first_section = re.search(r"^## \[", base, re.MULTILINE)
        new_section = f"## [Unreleased]\n\n### Changed\n\n{entry_block}\n\n"
        if first_section:
            pos = first_section.start()
            return base[:pos] + new_section + base[pos:]
        return base.rstrip("\n") + "\n\n" + new_section.rstrip("\n") + "\n"

    section_start = unreleased_match.end()
    next_release = re.search(r"^## \[", base[section_start:], re.MULTILINE)
    section_end = section_start + next_release.start() if next_release else len(base)
    unreleased_body = base[section_start:section_end]

    changed_re = re.compile(r"^### Changed[ \t]*$", re.MULTILINE)
    changed_match = changed_re.search(unreleased_body)

    if changed_match:
        insert_at = changed_match.end()
        before = unreleased_body[:insert_at].rstrip("\n")
        after = unreleased_body[insert_at:].lstrip("\n")
        if after:
            new_unreleased_body = f"{before}\n\n{entry_block}\n{after}"
        else:
            new_unreleased_body = f"{before}\n\n{entry_block}\n"
    else:
        existing = unreleased_body.strip("\n")
        if existing:
            new_unreleased_body = f"\n\n### Changed\n\n{entry_block}\n\n{existing}\n\n"
        else:
            new_unreleased_body = f"\n\n### Changed\n\n{entry_block}\n\n"

    result = base[:section_start] + new_unreleased_body + base[section_end:]
    if not next_release:
        result = result.rstrip("\n") + "\n"
    return result


def build_pr_body(updates: Sequence[ArtifactUpdate], modified_files: Sequence[str], date_str: str) -> str:
    """Build a structured Markdown pull request body summarizing all version bumps."""
    lines = [
        "## Summary",
        "",
        f"Automated weekly Maven Central check ({date_str}) detected newer stable releases for artifacts configured in `jbang-catalog.json`.",
        "",
        "| Type | Artifact | Previous | New | Maven Central |",
        "| :--- | :--- | :---: | :---: | :--- |",
    ]
    for upd in updates:
        kind = "Tool" if upd.is_tool else "JDBC Driver / Dependency"
        link = f"https://central.sonatype.com/artifact/{upd.group_id}/{upd.artifact_id}/{upd.new_version}"
        lines.append(
            f"| {kind} | `{upd.ga}` | `{upd.old_version}` | `{upd.new_version}` | [View]({link}) |"
        )

    if modified_files:
        lines.extend(["", "## Updated Files", ""])
        for rel_path in modified_files:
            lines.append(f"- `{rel_path}`")

    lines.extend(
        [
            "",
            "---",
            "_This Pull Request was automatically generated by the `Update Catalog Dependencies` GitHub Actions workflow._",
            "",
        ]
    )
    return "\n".join(lines)


def write_github_output(has_updates: bool, summary: str) -> None:
    output_file = os.environ.get("GITHUB_OUTPUT")
    if not output_file:
        return
    with open(output_file, "a", encoding="utf-8") as fh:
        fh.write(f"has_updates={'true' if has_updates else 'false'}\n")
        fh.write(f"summary={summary}\n")


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check Maven Central for newer JBang catalog tool & dependency versions."
    )
    parser.add_argument("--catalog", default="jbang-catalog.json", help="Path to jbang-catalog.json")
    parser.add_argument("--changelog", default="CHANGELOG.md", help="Path to CHANGELOG.md")
    parser.add_argument("--readme", default="README.md", help="Path to README.md")
    parser.add_argument("--docs-dir", default="docs/tools", help="Path to tool documentation directory")
    parser.add_argument(
        "--tools-only",
        action="store_true",
        help="Only check script-ref tools (skip bundled dependencies)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Check for updates and report results without modifying any files",
    )
    parser.add_argument(
        "--pr-body-file",
        default="",
        help="Optional path to write the Markdown pull request description",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=15,
        help="HTTP timeout in seconds per Maven Central request (default: 15)",
    )
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv)
    catalog_path = Path(args.catalog)
    changelog_path = Path(args.changelog)
    readme_path = Path(args.readme)
    docs_dir = Path(args.docs_dir)

    if not catalog_path.is_file():
        log_warning(f"Catalog file not found: {catalog_path}")
        write_github_output(False, "Catalog file not found")
        return 0

    try:
        catalog_data = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        log_warning(f"Failed to parse {catalog_path}: {exc}")
        write_github_output(False, "Failed to parse catalog")
        return 0

    aliases = catalog_data.get("aliases", {})
    if not isinstance(aliases, dict) or not aliases:
        print("No aliases found in catalog.")
        write_github_output(False, "No aliases found")
        return 0

    # Collect unique (group, artifact, version) entries and track tool vs dependency usage.
    tracked_keys: Dict[Tuple[str, str, str], bool] = {}
    tool_aliases: Dict[Tuple[str, str, str], Set[str]] = {}

    for alias_name, alias_cfg in aliases.items():
        if not isinstance(alias_cfg, dict):
            continue

        script_ref = alias_cfg.get("script-ref")
        if isinstance(script_ref, str):
            coord = parse_coordinate(script_ref)
            if coord:
                key = (coord.group_id, coord.artifact_id, coord.version)
                tracked_keys[key] = True
                tool_aliases.setdefault(key, set()).add(alias_name)

        if not args.tools_only:
            for dep in alias_cfg.get("dependencies", []) or []:
                if isinstance(dep, str):
                    coord = parse_coordinate(dep)
                    if coord:
                        key = (coord.group_id, coord.artifact_id, coord.version)
                        tracked_keys.setdefault(key, False)

    # Query Maven Central once per unique group:artifact.
    metadata_cache: Dict[Tuple[str, str], Optional[List[str]]] = {}
    updates: List[ArtifactUpdate] = []
    updates_by_key: Dict[Tuple[str, str, str], str] = {}

    for (group_id, artifact_id, current_version), is_tool in sorted(
        tracked_keys.items(), key=lambda item: (not item[1], item[0][0], item[0][1], item[0][2])
    ):
        ga_key = (group_id, artifact_id)
        if ga_key not in metadata_cache:
            metadata_cache[ga_key] = fetch_maven_versions(group_id, artifact_id, timeout=args.timeout)

        available_versions = metadata_cache[ga_key]
        if not available_versions:
            continue

        newer = find_newer_version(current_version, available_versions)
        if newer:
            print(f"UPDATE: {group_id}:{artifact_id} {current_version} -> {newer}")
            updates.append(
                ArtifactUpdate(
                    group_id=group_id,
                    artifact_id=artifact_id,
                    old_version=current_version,
                    new_version=newer,
                    is_tool=is_tool,
                )
            )
            updates_by_key[(group_id, artifact_id, current_version)] = newer
        else:
            print(f"UP-TO-DATE: {group_id}:{artifact_id}:{current_version}")

    if not updates:
        print("All tracked catalog artifacts are up to date.")
        write_github_output(False, "No updates found")
        return 0

    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    modified_files: List[str] = []

    if update_catalog(catalog_data, updates_by_key):
        modified_files.append(str(catalog_path))
        if not args.dry_run:
            catalog_path.write_text(json.dumps(catalog_data, indent=2) + "\n", encoding="utf-8")

    modified_docs = sync_documentation(
        readme_path=readme_path,
        docs_dir=docs_dir,
        updates=updates,
        tool_aliases=tool_aliases,
        dry_run=args.dry_run,
    )
    modified_files.extend(str(path) for path in modified_docs)

    existing_changelog = changelog_path.read_text(encoding="utf-8") if changelog_path.is_file() else ""
    new_changelog = update_changelog_content(existing_changelog, updates, date_str)
    if new_changelog != existing_changelog:
        modified_files.append(str(changelog_path))
        if not args.dry_run:
            changelog_path.write_text(new_changelog, encoding="utf-8")

    summary = ", ".join(f"{u.artifact_id} {u.old_version}->{u.new_version}" for u in updates)

    if args.pr_body_file:
        pr_body = build_pr_body(updates, modified_files, date_str)
        Path(args.pr_body_file).write_text(pr_body, encoding="utf-8")

    if args.dry_run:
        print(f"[DRY-RUN] Would update {len(updates)} artifact(s): {summary}")
        print(f"[DRY-RUN] Files affected: {', '.join(modified_files)}")
    else:
        print(f"Updated {len(updates)} artifact(s): {summary}")
        print(f"Modified files: {', '.join(modified_files)}")

    write_github_output(True, summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
