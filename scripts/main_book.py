#!/usr/bin/env python3
"""List, read, search, and verify the generated canonical textbook corpus."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CORPUS = ROOT / "downloads" / "main-book" / "geck-v3"
PUBLISHED_MANIFEST = ROOT / "data" / "main-book-manifest.json"


def require_published_manifest(value: dict[str, Any]) -> None:
    published = json.loads(PUBLISHED_MANIFEST.read_text(encoding="utf-8"))
    if value != published:
        raise ValueError(
            "local corpus manifest differs from data/main-book-manifest.json; rebuild the corpus"
        )


def load_manifest(corpus_root: Path) -> dict[str, Any]:
    path = corpus_root / "manifest.json"
    if not path.is_file():
        raise FileNotFoundError(
            f"main-book corpus is not built at {corpus_root}; run python scripts/build_main_book.py"
        )
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or not isinstance(value.get("units"), list):
        raise ValueError(f"invalid corpus manifest: {path}")
    require_published_manifest(value)
    return value


def safe_corpus_file(corpus_root: Path, relative_path: str) -> Path:
    if not isinstance(relative_path, str):
        raise ValueError("manifest path must be a string")
    root = corpus_root.resolve()
    relative = Path(relative_path)
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"manifest path escapes corpus root: {relative_path!r}")
    path = root
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError(f"refusing symlink in corpus path: {relative_path!r}")
    resolved = path.resolve()
    try:
        resolved.relative_to(root)
    except ValueError as error:
        raise ValueError(f"manifest path escapes corpus root: {relative_path!r}") from error
    return path


def find_unit(manifest: dict[str, Any], unit_id: str) -> dict[str, Any]:
    for unit in manifest["units"]:
        if unit.get("id") == unit_id:
            return unit
    raise KeyError(f"unknown unit id: {unit_id}")


def iter_units(
    manifest: dict[str, Any], chapter: str | None = None, kind: str | None = None
) -> Iterable[dict[str, Any]]:
    for unit in manifest["units"]:
        if chapter is not None and str(unit.get("chapter")) != chapter:
            continue
        if kind is not None and unit.get("kind") != kind:
            continue
        yield unit


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def verify_corpus(corpus_root: Path, manifest: dict[str, Any]) -> tuple[int, str]:
    require_published_manifest(manifest)
    digest = hashlib.sha256()
    unit_count = 0
    for unit in manifest["units"]:
        path = safe_corpus_file(corpus_root, unit["tex_path"])
        if not path.is_file():
            raise ValueError(f"missing unit file: {path}")
        actual = sha256_file(path)
        if actual != unit["sha256"]:
            raise ValueError(f"unit hash mismatch: {unit['id']}")
        with path.open("rb") as stream:
            while chunk := stream.read(1024 * 1024):
                digest.update(chunk)
        unit_count += 1
    reconstructed = digest.hexdigest()
    expected = manifest["verification"]["reconstructed_sha256"]
    if reconstructed != expected:
        raise ValueError(
            f"corpus reconstruction mismatch: expected {expected}, got {reconstructed}"
        )
    upstream = safe_corpus_file(
        corpus_root, f"upstream/{manifest['source']['entrypoint']}"
    )
    if sha256_file(upstream) != expected:
        raise ValueError("upstream entrypoint hash differs from reconstructed units")
    return unit_count, reconstructed


def print_unit_list(units: Iterable[dict[str, Any]], as_json: bool) -> None:
    values = list(units)
    if as_json:
        print(json.dumps(values, indent=2, ensure_ascii=False))
        return
    for unit in values:
        lines = unit["source_lines"]
        print(f"{unit['id']:<42} L{lines[0]}-{lines[1]}  {unit['title_text']}")


def search_units(
    corpus_root: Path, manifest: dict[str, Any], query: str, limit: int
) -> list[dict[str, Any]]:
    needle = query.casefold()
    matches: list[dict[str, Any]] = []
    for unit in manifest["units"]:
        path = safe_corpus_file(corpus_root, unit["text_path"])
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if needle not in line.casefold():
                continue
            matches.append(
                {
                    "unit_id": unit["id"],
                    "unit_title": unit["title_text"],
                    "unit_line": line_number,
                    "text": line.strip(),
                }
            )
            if len(matches) >= limit:
                return matches
    return matches


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS)
    commands = parser.add_subparsers(dest="command", required=True)

    list_parser = commands.add_parser("list", help="list stable textbook unit IDs")
    list_parser.add_argument("--chapter", help="filter by chapter number or appendix letter")
    list_parser.add_argument("--kind", help="filter by manifest unit kind")
    list_parser.add_argument("--json", action="store_true")

    show_parser = commands.add_parser("show", help="print one textbook unit")
    show_parser.add_argument("unit_id")
    show_parser.add_argument("--projection", choices=("tex", "text"), default="tex")

    path_parser = commands.add_parser("path", help="print the path of one textbook unit")
    path_parser.add_argument("unit_id")
    path_parser.add_argument("--projection", choices=("tex", "text"), default="tex")

    search_parser = commands.add_parser("search", help="search comment-stripped TeX units")
    search_parser.add_argument("query")
    search_parser.add_argument("--limit", type=int, default=20)
    search_parser.add_argument("--json", action="store_true")

    commands.add_parser("verify", help="verify unit and reconstruction hashes")
    args = parser.parse_args()

    try:
        corpus_root = args.corpus.resolve()
        manifest = load_manifest(corpus_root)
        if args.command == "list":
            print_unit_list(iter_units(manifest, args.chapter, args.kind), args.json)
        elif args.command in {"show", "path"}:
            unit = find_unit(manifest, args.unit_id)
            field = "tex_path" if args.projection == "tex" else "text_path"
            path = safe_corpus_file(corpus_root, unit[field])
            if args.command == "path":
                print(path)
            else:
                sys.stdout.write(path.read_text(encoding="utf-8"))
        elif args.command == "search":
            matches = search_units(corpus_root, manifest, args.query, args.limit)
            if args.json:
                print(json.dumps(matches, indent=2, ensure_ascii=False))
            else:
                for match in matches:
                    print(
                        f"{match['unit_id']}:{match['unit_line']}: "
                        f"{match['text']}"
                    )
        elif args.command == "verify":
            count, digest = verify_corpus(corpus_root, manifest)
            print(f"OK: {count} units reconstruct {digest}")
    except (FileNotFoundError, KeyError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
