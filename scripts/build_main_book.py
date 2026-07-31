#!/usr/bin/env python3
"""Build the canonical, chapter-addressable Lie theory textbook corpus."""

from __future__ import annotations

import argparse
import bisect
import hashlib
import json
import os
import re
import sys
import tarfile
import tempfile
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import IO, Any

import yaml

try:
    from .fetch_arxiv_source import download_arxiv_source, load_resources, safe_download_paths
except ImportError:  # Direct execution: python scripts/build_main_book.py
    from fetch_arxiv_source import download_arxiv_source, load_resources, safe_download_paths

ROOT = Path(__file__).resolve().parents[1]
MAINLINE_FILE = ROOT / "data" / "mainline.yaml"
MAX_ARCHIVE_MEMBERS = 1_000
MAX_ARCHIVE_BYTES = 250 * 1024 * 1024
STRUCTURE_RE = re.compile(
    r"(?m)^[ \t]*\\(?P<command>chapter|section)(?P<star>\*)?[ \t]*\{"
)
SPECIAL_BOUNDARIES = (
    ("appendix", re.compile(r"(?m)^[ \t]*\\appendix[ \t]*(?:%.*)?$")),
    ("bibliography", re.compile(r"(?m)^[ \t]*\\begin\{thebibliography\}")),
    ("index", re.compile(r"(?m)^[ \t]*\\begin\{theindex\}")),
)


@dataclass(frozen=True)
class Boundary:
    position: int
    command: str
    starred: bool = False
    title_tex: str = ""


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as stream:
        value = yaml.safe_load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative_path(value: str | PurePosixPath) -> PurePosixPath:
    path = PurePosixPath(value)
    if path.is_absolute() or not path.parts or ".." in path.parts:
        raise ValueError(f"unsafe generated path: {str(value)!r}")
    return path


def ensure_safe_directory(root: Path, relative: str | PurePosixPath) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    root = root.resolve()
    raw_path = PurePosixPath(relative)
    if not raw_path.parts:
        return root
    path = safe_relative_path(raw_path)
    current = root
    for part in path.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"refusing symlink in generated path: {current}")
        if current.exists() and not current.is_dir():
            raise ValueError(f"generated directory path is not a directory: {current}")
        current.mkdir(exist_ok=True)
    return current


def safe_output_file(root: Path, relative: str | PurePosixPath) -> Path:
    root = root.resolve()
    path = safe_relative_path(relative)
    parent = ensure_safe_directory(root, path.parent)
    target = parent / path.name
    if target.is_symlink():
        raise ValueError(f"refusing symlink output file: {target}")
    if target.exists() and not target.is_file():
        raise ValueError(f"generated file path is not a regular file: {target}")
    return target


def copy_and_hash(source: IO[bytes], destination: Path) -> tuple[int, str]:
    digest = hashlib.sha256()
    byte_count = 0
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            prefix=f".{destination.name}.",
            suffix=".part",
            dir=destination.parent,
            delete=False,
        ) as output:
            temporary = Path(output.name)
            while chunk := source.read(1024 * 1024):
                output.write(chunk)
                digest.update(chunk)
                byte_count += len(chunk)
        if destination.is_symlink():
            raise ValueError(f"refusing symlink output file: {destination}")
        os.replace(temporary, destination)
        temporary = None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return byte_count, digest.hexdigest()


def atomic_write_text(destination: Path, content: str) -> None:
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            prefix=f".{destination.name}.",
            suffix=".part",
            dir=destination.parent,
            delete=False,
        ) as output:
            temporary = Path(output.name)
            output.write(content)
        if destination.is_symlink():
            raise ValueError(f"refusing symlink output file: {destination}")
        os.replace(temporary, destination)
        temporary = None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def safe_archive_path(name: str) -> PurePosixPath:
    try:
        return safe_relative_path(name)
    except ValueError as error:
        raise ValueError(f"unsafe archive member path: {name!r}") from error


def safe_extract_tar(archive: Path, destination: Path) -> list[dict[str, Any]]:
    """Extract regular files only and return deterministic package metadata."""
    destination.mkdir(parents=True, exist_ok=True)
    destination = destination.resolve()
    package_files: list[dict[str, Any]] = []
    with tarfile.open(archive, "r:*") as bundle:
        members = bundle.getmembers()
        if len(members) > MAX_ARCHIVE_MEMBERS:
            raise ValueError(f"archive has too many members: {len(members)}")
        total_size = sum(member.size for member in members if member.isfile())
        if total_size > MAX_ARCHIVE_BYTES:
            raise ValueError(f"archive expands to {total_size} bytes; limit is {MAX_ARCHIVE_BYTES}")

        for member in members:
            relative = safe_archive_path(member.name)
            if member.isdir():
                ensure_safe_directory(destination, relative)
                continue
            if not member.isfile():
                raise ValueError(f"refusing non-regular archive member: {member.name!r}")
            target = safe_output_file(destination, relative)
            extracted = bundle.extractfile(member)
            if extracted is None:
                raise ValueError(f"cannot read archive member: {member.name!r}")
            byte_count, digest = copy_and_hash(extracted, target)
            package_files.append(
                {"path": relative.as_posix(), "bytes": byte_count, "sha256": digest}
            )
    return sorted(package_files, key=lambda item: item["path"])


def is_escaped(text: str, position: int) -> bool:
    backslashes = 0
    cursor = position - 1
    while cursor >= 0 and text[cursor] == "\\":
        backslashes += 1
        cursor -= 1
    return backslashes % 2 == 1


def read_braced(text: str, open_brace: int) -> tuple[str, int]:
    if text[open_brace] != "{":
        raise ValueError("read_braced must start on an opening brace")
    depth = 0
    for position in range(open_brace, len(text)):
        character = text[position]
        if character == "{" and not is_escaped(text, position):
            depth += 1
        elif character == "}" and not is_escaped(text, position):
            depth -= 1
            if depth == 0:
                return text[open_brace + 1 : position], position + 1
    raise ValueError(f"unclosed TeX group at character {open_brace}")


def discover_boundaries(text: str) -> list[Boundary]:
    boundaries = [Boundary(0, "preamble", title_tex="Preamble")]
    for match in STRUCTURE_RE.finditer(text):
        title, _ = read_braced(text, match.end() - 1)
        boundaries.append(
            Boundary(
                position=match.start(),
                command=match.group("command"),
                starred=bool(match.group("star")),
                title_tex=title.strip(),
            )
        )
    for command, pattern in SPECIAL_BOUNDARIES:
        for match in pattern.finditer(text):
            boundaries.append(Boundary(match.start(), command, title_tex=command.title()))
    boundaries.sort(key=lambda item: item.position)
    positions = [item.position for item in boundaries]
    if len(positions) != len(set(positions)):
        raise ValueError("two structural boundaries start at the same source position")
    return boundaries


def title_to_text(title: str) -> str:
    value = title.replace("~", " ").replace("--", "-")
    value = re.sub(r"\\ref\{([^{}]+)\}", r"[\1]", value)
    value = re.sub(r"\\(sf|rm|it|bf)\b", "", value)
    for _ in range(8):
        changed = re.sub(r"\\[A-Za-z@]+\*?(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", value)
        if changed == value:
            break
        value = changed
    value = re.sub(r"\\([A-Za-z@]+)", r"\1", value)
    value = value.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", value).strip()


def strip_tex_comments(text: str) -> str:
    output: list[str] = []
    for line in text.splitlines(keepends=True):
        cutoff = None
        for position, character in enumerate(line):
            if character == "%" and not is_escaped(line, position):
                cutoff = position
                break
        if cutoff is None:
            output.append(line)
            continue
        newline = "\n" if line.endswith("\n") else ""
        output.append(line[:cutoff].rstrip() + newline)
    return "".join(output)


def extract_label(segment: str) -> str | None:
    match = re.search(r"\\label\{([^{}]+)\}", segment[:2000])
    return match.group(1) if match else None


def assign_unit_id(
    boundary: Boundary,
    state: dict[str, Any],
) -> tuple[str, str, int | str | None, int | None]:
    command = boundary.command
    if command == "preamble":
        return "geck-v3.frontmatter.preamble", "preamble", None, None
    if command == "appendix":
        state["appendix_mode"] = True
        state["section"] = 0
        return "geck-v3.appendix.marker", "appendix-marker", "appendix", None
    if command == "chapter":
        state["section"] = 0
        if state["appendix_mode"]:
            state["appendix"] += 1
            letter = chr(ord("A") + state["appendix"] - 1)
            state["current_chapter"] = letter
            return f"geck-v3.appendix.{letter}.intro", "appendix-chapter", letter, None
        state["chapter"] += 1
        state["current_chapter"] = state["chapter"]
        return (
            f"geck-v3.chapter.{state['chapter']}.intro",
            "chapter",
            state["chapter"],
            None,
        )
    if command == "section":
        title_text = title_to_text(boundary.title_tex).lower()
        chapter = state["current_chapter"]
        chapter_prefix = (
            f"appendix.{chapter}" if isinstance(chapter, str) else f"chapter.{chapter}"
        )
        if boundary.starred:
            if "preface" in title_text:
                return "geck-v3.frontmatter.preface", "preface", None, None
            if title_text.startswith("notes on chapter"):
                return f"geck-v3.{chapter_prefix}.notes", "chapter-notes", chapter, None
            state["unnumbered"] += 1
            return (
                f"geck-v3.{chapter_prefix}.unnumbered.{state['unnumbered']}",
                "unnumbered-section",
                chapter,
                None,
            )
        state["section"] += 1
        return (
            f"geck-v3.{chapter_prefix}.section.{state['section']}",
            "section",
            chapter,
            state["section"],
        )
    if command == "bibliography":
        return "geck-v3.backmatter.bibliography", "bibliography", None, None
    if command == "index":
        return "geck-v3.backmatter.index", "index", None, None
    raise ValueError(f"unsupported boundary command: {command}")


def line_number(line_starts: list[int], position: int) -> int:
    return bisect.bisect_right(line_starts, position)


def split_source(
    text: str, corpus_root: Path, archive_sha256: str, package_files: list[dict[str, Any]]
) -> dict[str, Any]:
    corpus_root.mkdir(parents=True, exist_ok=True)
    corpus_root = corpus_root.resolve()
    boundaries = discover_boundaries(text)
    source_bytes = text.encode("utf-8")
    source_sha256 = sha256_bytes(source_bytes)
    line_starts = [0] + [index + 1 for index, value in enumerate(text) if value == "\n"]
    logical_line_count = len(text.splitlines())
    tex_root = ensure_safe_directory(corpus_root, "units/tex")
    text_root = ensure_safe_directory(corpus_root, "units/text")

    units: list[dict[str, Any]] = []
    segments: list[str] = []
    expected_tex: set[str] = set()
    expected_text: set[str] = set()
    state: dict[str, Any] = {
        "chapter": 0,
        "appendix": 0,
        "section": 0,
        "unnumbered": 0,
        "appendix_mode": False,
        "current_chapter": None,
    }

    for order, boundary in enumerate(boundaries, start=1):
        end = boundaries[order].position if order < len(boundaries) else len(text)
        segment = text[boundary.position:end]
        unit_id, kind, chapter, section = assign_unit_id(boundary, state)
        if any(item["id"] == unit_id for item in units):
            raise ValueError(f"duplicate generated unit id: {unit_id}")
        filename_base = f"{order:03d}-{unit_id.removeprefix('geck-v3.').replace('.', '-')}"
        tex_name = filename_base + ".tex"
        text_name = filename_base + ".txt"
        tex_path = safe_output_file(corpus_root, f"units/tex/{tex_name}")
        search_path = safe_output_file(corpus_root, f"units/text/{text_name}")
        atomic_write_text(tex_path, segment)
        search_projection = strip_tex_comments(segment)
        atomic_write_text(search_path, search_projection)
        expected_tex.add(tex_name)
        expected_text.add(text_name)
        segments.append(segment)

        start_line = line_number(line_starts, boundary.position)
        end_line = (
            line_number(line_starts, end) - 1 if end < len(text) else logical_line_count
        )
        byte_start = len(text[: boundary.position].encode("utf-8"))
        byte_end = byte_start + len(segment.encode("utf-8"))
        units.append(
            {
                "id": unit_id,
                "order": order,
                "kind": kind,
                "chapter": chapter,
                "section": section,
                "title_tex": boundary.title_tex,
                "title_text": title_to_text(boundary.title_tex),
                "label": extract_label(segment),
                "source_lines": [start_line, end_line],
                "source_chars": [boundary.position, end],
                "source_bytes": [byte_start, byte_end],
                "bytes": len(segment.encode("utf-8")),
                "sha256": sha256_bytes(segment.encode("utf-8")),
                "tex_path": f"units/tex/{tex_name}",
                "text_path": f"units/text/{text_name}",
            }
        )

    for path in tex_root.glob("*.tex"):
        if path.name not in expected_tex:
            path.unlink()
    for path in text_root.glob("*.txt"):
        if path.name not in expected_text:
            path.unlink()

    reconstruction = "".join(segments).encode("utf-8")
    reconstruction_sha256 = sha256_bytes(reconstruction)
    if reconstruction != source_bytes:
        raise ValueError("unit concatenation does not exactly reconstruct the source TeX")

    counts: dict[str, int] = {}
    for unit in units:
        counts[unit["kind"]] = counts.get(unit["kind"], 0) + 1
    return {
        "schema_version": 1,
        "corpus_id": "geck-lie-mainline-v3",
        "canonical_resource_id": "geck-lie-algebras-chevalley-groups",
        "source": {
            "arxiv_id": "2404.11472",
            "version": "v3",
            "archive_sha256": archive_sha256,
            "entrypoint": "kliech25.tex",
            "entrypoint_bytes": len(source_bytes),
            "entrypoint_characters": len(text),
            "entrypoint_lines": logical_line_count,
            "entrypoint_sha256": source_sha256,
            "package_files": package_files,
        },
        "verification": {
            "coverage_complete": True,
            "unit_bytes": sum(item["bytes"] for item in units),
            "reconstructed_sha256": reconstruction_sha256,
            "matches_entrypoint": reconstruction_sha256 == source_sha256,
        },
        "statistics": {
            "unit_count": len(units),
            "main_chapter_count": counts.get("chapter", 0),
            "appendix_chapter_count": counts.get("appendix-chapter", 0),
            "numbered_section_count": counts.get("section", 0),
            "chapter_notes_count": counts.get("chapter-notes", 0),
            "units_by_kind": counts,
        },
        "units": units,
    }


def write_local_readme(corpus_root: Path, manifest: dict[str, Any]) -> None:
    source = manifest["source"]
    stats = manifest["statistics"]
    content = f"""# Geck v3 local main-book corpus

This directory is generated by `python scripts/build_main_book.py` and is intentionally
ignored by Git.

- Exact source: `upstream/{source['entrypoint']}`
- Exact TeX units: `units/tex/`
- Comment-stripped search projections: `units/text/`
- Machine manifest: `manifest.json`
- Source bytes: {source['entrypoint_bytes']}
- Source characters: {source['entrypoint_characters']}
- Source lines: {source['entrypoint_lines']}
- Units: {stats['unit_count']}
- Exact reconstruction: `{manifest['verification']['reconstructed_sha256']}`

The `.tex` units are the source of truth. Concatenating them in manifest order reproduces
the upstream entrypoint byte-for-byte. The `.txt` files are lossy search projections.
Third-party text remains under its upstream license and is not automatically relicensed
by the MIT license of Lie-Resource.
"""
    path = safe_output_file(corpus_root, "README.md")
    atomic_write_text(path, content)


def build(args: argparse.Namespace) -> dict[str, Any]:
    mainline = load_yaml(MAINLINE_FILE)
    resources = load_resources()
    resource_id = mainline.get("canonical_resource_id")
    if not isinstance(resource_id, str):
        raise ValueError("mainline canonical_resource_id must be a string")
    item = resources.get(resource_id)
    if item is None:
        raise ValueError(f"canonical resource {resource_id!r} is not configured")

    download_root = ROOT / "downloads"
    _, configured_archive = safe_download_paths(download_root, item)
    if args.force_download or not configured_archive.exists():
        download_arxiv_source(item, download_root, force=args.force_download)
    archive_sha256 = sha256_file(configured_archive)
    expected_archive_sha256 = mainline["source"]["archive_sha256"]
    if archive_sha256 != expected_archive_sha256:
        raise ValueError(
            f"archive hash mismatch: expected {expected_archive_sha256}, got {archive_sha256}"
        )

    args.output.mkdir(parents=True, exist_ok=True)
    corpus_root = args.output.resolve()
    upstream_root = ensure_safe_directory(corpus_root, "upstream")
    package_files = safe_extract_tar(configured_archive, upstream_root)
    entrypoint = upstream_root / mainline["source"]["entrypoint"]
    if not entrypoint.is_file():
        raise ValueError(f"source entrypoint is missing after extraction: {entrypoint}")
    source_text = entrypoint.read_bytes().decode("utf-8")
    manifest = split_source(source_text, corpus_root, archive_sha256, package_files)
    for field in ("entrypoint_sha256", "entrypoint_bytes", "entrypoint_lines"):
        actual = manifest["source"][field]
        expected = mainline["source"][field]
        if actual != expected:
            raise ValueError(f"{field} mismatch: expected {expected}, got {actual}")
    expected_units = mainline["corpus"]["expected_unit_count"]
    if manifest["statistics"]["unit_count"] != expected_units:
        raise ValueError(
            f"unit count mismatch: expected {expected_units}, "
            f"got {manifest['statistics']['unit_count']}"
        )
    manifest_path = safe_output_file(corpus_root, "manifest.json")
    atomic_write_text(manifest_path, json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    write_local_readme(corpus_root, manifest)

    published_path = ROOT / mainline["corpus"]["published_manifest"]
    if args.refresh_manifest:
        if published_path.is_symlink():
            raise ValueError(f"refusing symlink published manifest: {published_path}")
        atomic_write_text(
            published_path, json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
        )
    elif published_path.exists():
        published = json.loads(published_path.read_text(encoding="utf-8"))
        if published != manifest:
            raise ValueError(
                f"generated manifest differs from {published_path.relative_to(ROOT)}; "
                "review the source and run with --refresh-manifest"
            )
    else:
        raise ValueError(
            f"published manifest is missing: {published_path.relative_to(ROOT)}; "
            "run once with --refresh-manifest"
        )
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "downloads" / "main-book" / "geck-v3",
        help="local corpus output directory",
    )
    parser.add_argument(
        "--force-download", action="store_true", help="redownload the pinned source archive"
    )
    parser.add_argument(
        "--refresh-manifest",
        action="store_true",
        help="replace data/main-book-manifest.json after reviewing an upstream change",
    )
    args = parser.parse_args()
    try:
        manifest = build(args)
    except (OSError, ValueError, tarfile.TarError, yaml.YAMLError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    stats = manifest["statistics"]
    source = manifest["source"]
    print(
        f"Built {manifest['corpus_id']}: {source['entrypoint_bytes']} bytes, "
        f"{source['entrypoint_lines']} lines, {stats['unit_count']} addressable units"
    )
    print(f"Exact reconstruction SHA-256: {manifest['verification']['reconstructed_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
