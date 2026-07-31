#!/usr/bin/env python3
"""Validate Lie Resource YAML data and local Markdown links."""

from __future__ import annotations

import argparse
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
        theorem_data = load_yaml("data/theorems.yaml")
        concept_ids = validate_concepts(concept_data)
        resource_count, urls = validate_resources(resource_data, concept_ids)
        locations = validate_outline(outline_data)
        theorem_count = validate_theorems(theorem_data, concept_ids, locations)
        local_links = validate_markdown_links()
        if args.check_urls:
            check_remote_urls(urls)
    except (OSError, yaml.YAMLError, ValidationError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(
        f"OK: {len(concept_ids)} concepts, {resource_count} resources, "
        f"{theorem_count} theorems, {len(locations)} GTM sections, "
        f"{local_links} local links"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
