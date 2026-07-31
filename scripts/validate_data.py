#!/usr/bin/env python3
"""Validate Lie Resource YAML data and local Markdown links."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

import yaml

ROOT = Path(__file__).resolve().parents[1]
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
ACCESS_STATUSES = {"subscription", "open-read", "author-posted", "public-repository"}
REUSE_STATUSES = {
    "all-rights-reserved",
    "license-review",
    "limited-permission",
    "open-license",
    "no-license",
}


class ValidationError(RuntimeError):
    pass


def load_yaml(relative_path: str) -> dict[str, Any]:
    path = ROOT / relative_path
    with path.open(encoding="utf-8") as stream:
        data = yaml.safe_load(stream)
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValidationError(f"{relative_path}: expected schema_version: 1")
    return data


def load_json(relative_path: str) -> dict[str, Any]:
    path = ROOT / relative_path
    with path.open(encoding="utf-8") as stream:
        data = json.load(stream)
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValidationError(f"{relative_path}: expected schema_version: 1")
    return data


def unique_ids(items: list[dict[str, Any]], label: str) -> set[str]:
    seen: set[str] = set()
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValidationError(f"{label}[{index}]: expected a mapping")
        item_id = item.get("id")
        if not isinstance(item_id, str) or not ID_RE.fullmatch(item_id):
            raise ValidationError(f"{label}[{index}]: invalid id {item_id!r}")
        if item_id in seen:
            raise ValidationError(f"{label}: duplicate id {item_id}")
        seen.add(item_id)
    return seen


def validate_concepts(data: dict[str, Any]) -> set[str]:
    concepts = data.get("concepts")
    if not isinstance(concepts, list) or not concepts:
        raise ValidationError("data/concepts.yaml: concepts must be a non-empty list")
    ids = unique_ids(concepts, "concepts")
    graph: dict[str, list[str]] = {}
    for item in concepts:
        prerequisites = item.get("prerequisites", [])
        if not isinstance(prerequisites, list):
            raise ValidationError(f"concept {item['id']}: prerequisites must be a list")
        unknown = set(prerequisites) - ids
        if unknown:
            raise ValidationError(f"concept {item['id']}: unknown prerequisites {sorted(unknown)}")
        graph[item["id"]] = prerequisites

    state: dict[str, int] = {}

    def visit(node: str, trail: list[str]) -> None:
        marker = state.get(node, 0)
        if marker == 1:
            raise ValidationError(f"concept dependency cycle: {' -> '.join(trail + [node])}")
        if marker == 2:
            return
        state[node] = 1
        for parent in graph[node]:
            visit(parent, trail + [node])
        state[node] = 2

    for concept_id in ids:
        visit(concept_id, [])
    return ids


def validate_resources(data: dict[str, Any], concept_ids: set[str]) -> tuple[int, list[str]]:
    resources = data.get("resources")
    if not isinstance(resources, list) or not resources:
        raise ValidationError("data/resources.yaml: resources must be a non-empty list")
    unique_ids(resources, "resources")
    urls: list[str] = []
    for item in resources:
        for field in ("title", "authors", "year", "kind", "access", "source", "reuse"):
            if field not in item:
                raise ValidationError(f"resource {item['id']}: missing {field}")
        if not isinstance(item["authors"], list) or not item["authors"]:
            raise ValidationError(f"resource {item['id']}: authors must be non-empty")
        if not all(isinstance(author, str) and author.strip() for author in item["authors"]):
            raise ValidationError(f"resource {item['id']}: every author must be a string")
        if "contributors" in item and not isinstance(item["contributors"], list):
            raise ValidationError(f"resource {item['id']}: contributors must be a list")
        if not isinstance(item["year"], int) or not 1900 <= item["year"] <= 2100:
            raise ValidationError(f"resource {item['id']}: invalid year {item['year']!r}")
        for field in ("access", "source", "reuse"):
            if not isinstance(item[field], dict):
                raise ValidationError(f"resource {item['id']}: {field} must be a mapping")
        if item["access"].get("status") not in ACCESS_STATUSES:
            raise ValidationError(f"resource {item['id']}: invalid access status")
        if item["reuse"].get("status") not in REUSE_STATUSES:
            raise ValidationError(f"resource {item['id']}: invalid reuse status")
        if item["reuse"].get("redistributable") not in {True, False, "conditional"}:
            raise ValidationError(f"resource {item['id']}: invalid redistributable value")
        if not isinstance(item["source"].get("available"), bool):
            raise ValidationError(f"resource {item['id']}: source.available must be boolean")
        topics = item.get("topics", [])
        unknown = set(topics) - concept_ids
        if unknown:
            raise ValidationError(f"resource {item['id']}: unknown topics {sorted(unknown)}")
        resource_urls = item.get("urls", {})
        if not isinstance(resource_urls, dict) or "canonical" not in resource_urls:
            raise ValidationError(f"resource {item['id']}: canonical URL is required")
        for name, url in resource_urls.items():
            if not isinstance(url, str):
                raise ValidationError(f"resource {item['id']}: URL {name} must be a string")
            parsed = urlparse(url)
            if parsed.scheme not in {"http", "https"} or not parsed.netloc:
                raise ValidationError(f"resource {item['id']}: malformed URL {name}={url!r}")
            urls.append(url)
        source = item["source"]
        if source.get("available") and "source" not in resource_urls:
            raise ValidationError(f"resource {item['id']}: source is available but URL is missing")
        if source.get("fetcher") == "arxiv":
            for field in ("archive_format", "archive_filename", "entrypoint"):
                if not source.get(field):
                    raise ValidationError(f"resource {item['id']}: arXiv source missing {field}")
            archive_name = Path(source["archive_filename"])
            if archive_name.is_absolute() or archive_name.name != source["archive_filename"]:
                raise ValidationError(
                    f"resource {item['id']}: archive_filename must be a plain filename"
                )
            entrypoint = Path(source["entrypoint"])
            if entrypoint.is_absolute() or ".." in entrypoint.parts:
                raise ValidationError(f"resource {item['id']}: unsafe source entrypoint")
    return len(resources), sorted(set(urls))


def validate_outline(data: dict[str, Any]) -> set[tuple[int, int]]:
    chapters = data.get("chapters")
    if not isinstance(chapters, list) or [item.get("number") for item in chapters] != list(range(1, 8)):
        raise ValidationError("GTM 009 outline must contain chapters 1 through 7 in order")
    locations: set[tuple[int, int]] = set()
    section_numbers: list[int] = []
    for chapter in chapters:
        pages = chapter.get("pages")
        if not isinstance(pages, list) or len(pages) != 2 or pages[0] > pages[1]:
            raise ValidationError(f"chapter {chapter['number']}: invalid page range")
        for section in chapter.get("sections", []):
            number = section.get("number")
            section_numbers.append(number)
            locations.add((chapter["number"], number))
    if section_numbers != list(range(1, 28)):
        raise ValidationError("GTM 009 outline must contain sections 1 through 27 in order")
    return locations


def validate_carter_outline(data: dict[str, Any], resources: dict[str, Any]) -> int:
    book = data.get("book")
    chapters = data.get("chapters")
    if not isinstance(book, dict) or not isinstance(chapters, list):
        raise ValidationError("Carter outline requires book and chapters")
    resource_by_id = {item["id"]: item for item in resources.get("resources", [])}
    resource = resource_by_id.get(book.get("id"))
    if resource is None:
        raise ValidationError("Carter outline references an unknown resource")
    if book.get("official_toc") != resource.get("urls", {}).get("toc"):
        raise ValidationError("Carter outline TOC URL differs from resource metadata")
    numbers = [item.get("number") for item in chapters]
    if numbers != [*range(1, 22), "appendix"]:
        raise ValidationError("Carter outline must contain Chapters 1--21 and the appendix")
    pages = [item.get("page") for item in chapters]
    if not all(isinstance(page, int) for page in pages) or pages != sorted(set(pages)):
        raise ValidationError("Carter outline pages must be strictly increasing integers")
    if not all(isinstance(item.get("title"), str) and item["title"] for item in chapters):
        raise ValidationError("Carter outline chapters require titles")
    return len(chapters)


def validate_theorems(
    data: dict[str, Any], concept_ids: set[str], locations: set[tuple[int, int]]
) -> int:
    theorems = data.get("theorems")
    if not isinstance(theorems, list) or not theorems:
        raise ValidationError("data/theorems.yaml: theorems must be a non-empty list")
    unique_ids(theorems, "theorems")
    for item in theorems:
        unknown = set(item.get("concepts", [])) - concept_ids
        if unknown:
            raise ValidationError(f"theorem {item['id']}: unknown concepts {sorted(unknown)}")
        location = item.get("gtm009", {})
        pair = (location.get("chapter"), location.get("section"))
        if pair not in locations:
            raise ValidationError(f"theorem {item['id']}: invalid GTM 009 location {pair}")
    return len(theorems)


def validate_mainline(
    mainline: dict[str, Any], manifest: dict[str, Any], resources: dict[str, Any]
) -> int:
    resource_items = resources.get("resources", [])
    resource_by_id = {item["id"]: item for item in resource_items}
    canonical_id = mainline.get("canonical_resource_id")
    if canonical_id not in resource_by_id:
        raise ValidationError(f"mainline references unknown resource {canonical_id!r}")
    canonical_roles = [item["id"] for item in resource_items if item.get("role") == "canonical-main-book"]
    if canonical_roles != [canonical_id]:
        raise ValidationError(
            f"exactly one canonical-main-book is required; found {canonical_roles}"
        )
    canonical = resource_by_id[canonical_id]
    if canonical.get("source", {}).get("complete") is not True:
        raise ValidationError("canonical main-book resource must declare complete source")
    if canonical.get("reuse", {}).get("redistributable") is not False:
        raise ValidationError("canonical source is not licensed for downstream redistribution")
    if mainline.get("corpus", {}).get("public_full_text") is not False:
        raise ValidationError("canonical third-party full text must remain local-only")
    source = mainline.get("source")
    if not isinstance(source, dict):
        raise ValidationError("mainline source must be a mapping")
    for field in (
        "source_url",
        "archive_filename",
        "archive_sha256",
        "entrypoint",
        "entrypoint_sha256",
    ):
        if not isinstance(source.get(field), str) or not source[field]:
            raise ValidationError(f"mainline source missing {field}")
    if source["source_url"] != canonical["urls"].get("source"):
        raise ValidationError("mainline source URL differs from the canonical resource")
    if source["archive_filename"] != canonical["source"].get("archive_filename"):
        raise ValidationError("mainline archive filename differs from the canonical resource")
    if source["entrypoint"] != canonical["source"].get("entrypoint"):
        raise ValidationError("mainline entrypoint differs from the canonical resource")
    if not re.fullmatch(r"[0-9a-f]{64}", source["archive_sha256"]):
        raise ValidationError("mainline archive SHA-256 is malformed")

    if manifest.get("corpus_id") != mainline.get("mainline_id"):
        raise ValidationError("published manifest corpus_id differs from mainline_id")
    if manifest.get("canonical_resource_id") != canonical_id:
        raise ValidationError("published manifest uses a different canonical resource")
    manifest_source = manifest.get("source", {})
    if manifest_source.get("archive_sha256") != source["archive_sha256"]:
        raise ValidationError("published manifest archive hash differs from mainline")
    for field in ("entrypoint_sha256", "entrypoint_bytes", "entrypoint_lines"):
        if manifest_source.get(field) != source.get(field):
            raise ValidationError(f"published manifest {field} differs from mainline")
    verification = manifest.get("verification", {})
    if verification.get("coverage_complete") is not True or verification.get("matches_entrypoint") is not True:
        raise ValidationError("published main-book manifest does not prove complete coverage")
    if verification.get("reconstructed_sha256") != manifest_source.get("entrypoint_sha256"):
        raise ValidationError("published manifest reconstruction hash does not match the source")

    units = manifest.get("units")
    if not isinstance(units, list) or not units:
        raise ValidationError("published main-book manifest must contain units")
    unit_ids = [item.get("id") for item in units]
    if len(unit_ids) != len(set(unit_ids)):
        raise ValidationError("published main-book manifest has duplicate unit IDs")
    if [item.get("order") for item in units] != list(range(1, len(units) + 1)):
        raise ValidationError("published main-book unit order is not contiguous")
    expected_byte_start = 0
    expected_char_start = 0
    expected_line_start = 1
    paths: set[str] = set()
    for item in units:
        unit_id = item.get("id")
        if not isinstance(unit_id, str) or not unit_id.startswith("geck-v3."):
            raise ValidationError(f"invalid main-book unit ID {unit_id!r}")
        byte_range = item.get("source_bytes")
        char_range = item.get("source_chars")
        line_range = item.get("source_lines")
        if not all(isinstance(value, list) and len(value) == 2 for value in (byte_range, char_range, line_range)):
            raise ValidationError(f"unit {unit_id}: malformed source range")
        if byte_range[0] != expected_byte_start or byte_range[1] < byte_range[0]:
            raise ValidationError(f"unit {unit_id}: non-contiguous byte range")
        if char_range[0] != expected_char_start or char_range[1] < char_range[0]:
            raise ValidationError(f"unit {unit_id}: non-contiguous character range")
        if line_range[0] != expected_line_start or line_range[1] < line_range[0]:
            raise ValidationError(f"unit {unit_id}: non-contiguous line range")
        if item.get("bytes") != byte_range[1] - byte_range[0]:
            raise ValidationError(f"unit {unit_id}: byte count differs from source range")
        expected_byte_start = byte_range[1]
        expected_char_start = char_range[1]
        expected_line_start = line_range[1] + 1
        for field in ("tex_path", "text_path"):
            path = item.get(field)
            if not isinstance(path, str) or Path(path).is_absolute() or ".." in Path(path).parts:
                raise ValidationError(f"unit {unit_id}: unsafe {field}")
            if path in paths:
                raise ValidationError(f"unit {unit_id}: duplicate generated path {path}")
            paths.add(path)
    if expected_byte_start != manifest_source.get("entrypoint_bytes"):
        raise ValidationError("main-book units do not cover all source bytes")
    if expected_char_start != manifest_source.get("entrypoint_characters"):
        raise ValidationError("main-book units do not cover all source characters")
    if expected_line_start - 1 != manifest_source.get("entrypoint_lines"):
        raise ValidationError("main-book units do not cover all source lines")
    if verification.get("unit_bytes") != expected_byte_start:
        raise ValidationError("main-book verification unit_bytes is inconsistent")
    if len(units) != mainline.get("corpus", {}).get("expected_unit_count"):
        raise ValidationError("main-book unit count differs from mainline expectation")

    resource_ids = set(resource_by_id)
    for supplement in mainline.get("supplements", []):
        if supplement.get("resource_id") not in resource_ids:
            raise ValidationError(f"mainline has unknown supplement {supplement!r}")
    return len(units)


def validate_markdown_links() -> int:
    checked = 0
    paths = {
        *ROOT.glob("*.md"),
        *(ROOT / "docs").rglob("*.md"),
        *(ROOT / ".github").rglob("*.md"),
    }
    for path in sorted(paths):
        text = path.read_text(encoding="utf-8")
        for raw_target in MD_LINK_RE.findall(text):
            target = raw_target.split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            local = (path.parent / target).resolve()
            try:
                local.relative_to(ROOT)
            except ValueError as error:
                raise ValidationError(
                    f"{path.relative_to(ROOT)}: local link escapes repository: {raw_target}"
                ) from error
            if not local.exists():
                raise ValidationError(f"{path.relative_to(ROOT)}: broken local link {raw_target}")
            checked += 1
    return checked


def check_remote_urls(urls: list[str]) -> None:
    failures: list[str] = []
    for url in urls:
        request = Request(url, headers={"User-Agent": "OmniCAS-Lie-Resource/0.1"}, method="HEAD")
        try:
            with urlopen(request, timeout=20) as response:
                status = response.status
            print(f"URL {status}: {url}")
        except HTTPError as error:
            if error.code in {401, 403, 405, 429}:
                print(f"URL {error.code} (reachable/restricted): {url}")
            else:
                failures.append(f"{error.code}: {url}")
        except (URLError, TimeoutError) as error:
            failures.append(f"{error}: {url}")
    if failures:
        raise ValidationError("remote URL failures:\n  " + "\n  ".join(failures))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-urls", action="store_true", help="probe external URLs")
    args = parser.parse_args()
    try:
        concept_data = load_yaml("data/concepts.yaml")
        resource_data = load_yaml("data/resources.yaml")
        outline_data = load_yaml("data/gtm009-outline.yaml")
        carter_outline_data = load_yaml("data/carter-outline.yaml")
        theorem_data = load_yaml("data/theorems.yaml")
        mainline_data = load_yaml("data/mainline.yaml")
        main_book_manifest = load_json("data/main-book-manifest.json")
        concept_ids = validate_concepts(concept_data)
        resource_count, urls = validate_resources(resource_data, concept_ids)
        locations = validate_outline(outline_data)
        carter_chapters = validate_carter_outline(carter_outline_data, resource_data)
        theorem_count = validate_theorems(theorem_data, concept_ids, locations)
        main_book_units = validate_mainline(mainline_data, main_book_manifest, resource_data)
        local_links = validate_markdown_links()
        if args.check_urls:
            check_remote_urls(urls)
    except (OSError, yaml.YAMLError, ValidationError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(
        f"OK: {len(concept_ids)} concepts, {resource_count} resources, "
        f"{theorem_count} theorems, {len(locations)} GTM sections, "
        f"{carter_chapters} Carter units, "
        f"{main_book_units} main-book units, "
        f"{local_links} local links"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
