#!/usr/bin/env python3
"""Download an arXiv source archive into the ignored downloads directory."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

import yaml

ROOT = Path(__file__).resolve().parents[1]
RESOURCE_FILE = ROOT / "data" / "resources.yaml"
RESOURCE_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def load_resources() -> dict[str, dict]:
    with RESOURCE_FILE.open(encoding="utf-8") as stream:
        data = yaml.safe_load(stream)
    if not isinstance(data, dict) or not isinstance(data.get("resources"), list):
        raise ValueError("data/resources.yaml has an invalid top-level structure")
    resources: dict[str, dict] = {}
    for index, item in enumerate(data["resources"]):
        if not isinstance(item, dict):
            raise ValueError(f"resources[{index}] must be a mapping")
        resource_id = item.get("id")
        if not isinstance(resource_id, str) or not RESOURCE_ID_RE.fullmatch(resource_id):
            raise ValueError(f"resources[{index}] has an unsafe id")
        resources[resource_id] = item
    return resources


def available_arxiv_sources(resources: dict[str, dict]) -> list[dict]:
    return [
        item
        for item in resources.values()
        if item.get("source", {}).get("available")
        and item.get("source", {}).get("fetcher") == "arxiv"
    ]


def safe_download_paths(destination: Path, item: dict) -> tuple[Path, Path]:
    resource_id = item.get("id")
    if not isinstance(resource_id, str) or not RESOURCE_ID_RE.fullmatch(resource_id):
        raise ValueError(f"unsafe resource id {resource_id!r}")
    source = item.get("source")
    if not isinstance(source, dict):
        raise ValueError(f"resource {resource_id}: source must be a mapping")
    filename = source.get("archive_filename")
    if not isinstance(filename, str) or Path(filename).name != filename:
        raise ValueError(f"resource {resource_id}: unsafe archive filename {filename!r}")

    destination = destination.expanduser().resolve()
    target_dir = (destination / resource_id).resolve()
    archive = (target_dir / filename).resolve()
    try:
        target_dir.relative_to(destination)
        archive.relative_to(target_dir)
    except ValueError as error:
        raise ValueError(f"resource {resource_id}: download path escapes destination") from error
    return target_dir, archive


def download_arxiv_source(
    item: dict,
    destination: Path,
    *,
    force: bool = False,
    timeout: int = 120,
    attempts: int = 3,
) -> tuple[Path, Path]:
    """Download one configured arXiv source and return archive and metadata paths."""
    if attempts < 1:
        raise ValueError("download attempts must be at least one")
    source_url = item.get("urls", {}).get("source")
    if not isinstance(source_url, str):
        raise ValueError(f"invalid source URL {source_url!r}")
    parsed = urlparse(source_url)
    if parsed.scheme != "https" or parsed.hostname not in {"arxiv.org", "export.arxiv.org"}:
        raise ValueError(f"refusing non-arXiv source URL {source_url}")

    target_dir, archive = safe_download_paths(destination, item)
    target_dir.mkdir(parents=True, exist_ok=True)
    if archive.exists() and not force:
        raise FileExistsError(f"{archive} already exists; pass --force to replace it")

    request = Request(source_url, headers={"User-Agent": "OmniCAS-Lie-Resource/0.2"})
    digest = hashlib.sha256()
    byte_count = 0
    for attempt in range(1, attempts + 1):
        temporary: Path | None = None
        digest = hashlib.sha256()
        byte_count = 0
        try:
            with tempfile.NamedTemporaryFile(
                mode="wb",
                prefix=f".{archive.name}.",
                suffix=".part",
                dir=target_dir,
                delete=False,
            ) as output:
                temporary = Path(output.name)
                with urlopen(request, timeout=timeout) as response:
                    final_host = urlparse(response.geturl()).hostname
                    if final_host not in {"arxiv.org", "export.arxiv.org"}:
                        raise ValueError(f"refusing redirected source host {final_host!r}")
                    while chunk := response.read(1024 * 1024):
                        output.write(chunk)
                        digest.update(chunk)
                        byte_count += len(chunk)
            os.replace(temporary, archive)
            temporary = None
            break
        except (TimeoutError, URLError):
            if attempt == attempts:
                raise
            time.sleep(2 ** (attempt - 1))
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    metadata = {
        "resource_id": item["id"],
        "title": item["title"],
        "source_url": source_url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "archive": archive.name,
        "bytes": byte_count,
        "sha256": digest.hexdigest(),
        "archive_format": item["source"]["archive_format"],
        "expected_entrypoint": item["source"]["entrypoint"],
        "reuse": item["reuse"],
    }
    metadata_path = target_dir / "source-metadata.json"
    metadata_content = json.dumps(metadata, indent=2, ensure_ascii=False) + "\n"
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        prefix=".source-metadata.",
        suffix=".part",
        dir=target_dir,
        delete=False,
    ) as output:
        metadata_temporary = Path(output.name)
        output.write(metadata_content)
    try:
        os.replace(metadata_temporary, metadata_path)
    finally:
        metadata_temporary.unlink(missing_ok=True)
    return archive, metadata_path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true", help="list downloadable arXiv sources")
    parser.add_argument("--id", help="resource id from data/resources.yaml")
    parser.add_argument("--dest", type=Path, default=ROOT / "downloads")
    parser.add_argument("--force", action="store_true", help="replace an existing archive")
    args = parser.parse_args()

    try:
        resources = load_resources()
    except (OSError, KeyError, TypeError, ValueError, yaml.YAMLError) as error:
        print(f"ERROR: cannot load resource data: {error}", file=sys.stderr)
        return 2
    downloadable = available_arxiv_sources(resources)
    if args.list:
        for item in downloadable:
            source = item["source"]
            print(f"{item['id']}: {source['entrypoint']} ({source['archive_format']})")
        return 0
    if not args.id:
        parser.error("pass --id or --list")
    item = resources.get(args.id)
    if not item or item not in downloadable:
        print(f"ERROR: {args.id!r} is not a configured arXiv source", file=sys.stderr)
        return 2

    try:
        archive, _ = download_arxiv_source(item, args.dest, force=args.force)
    except (FileExistsError, OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    print(f"Downloaded {archive}")
    print(f"Expected entry point after inspection/extraction: {item['source']['entrypoint']}")
    print("The downloads directory is git-ignored; review the source license before reuse.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
