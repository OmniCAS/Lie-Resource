from __future__ import annotations

import io
import json
import tarfile
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts import build_main_book, main_book, validate_data


class MainBookBuildTests(unittest.TestCase):
    def test_nested_tex_titles_are_discovered(self) -> None:
        source = (
            "preamble\n"
            "\\section*{Preface}\ntext\n"
            "\\chapter{A {Nested} Chapter}\\label{chapter}\nintro\n"
            "\\section{The elements $x_{\\alpha}$ in $G_K$}\\label{section}\nbody\n"
            "\\begin{thebibliography}{1}\nentry\n"
            "\\begin{theindex}\nindex\n"
        )
        boundaries = build_main_book.discover_boundaries(source)
        self.assertEqual(
            [item.command for item in boundaries],
            ["preamble", "section", "chapter", "section", "bibliography", "index"],
        )
        self.assertEqual(boundaries[2].title_tex, "A {Nested} Chapter")
        self.assertEqual(boundaries[3].title_tex, "The elements $x_{\\alpha}$ in $G_K$")

    def test_tar_path_traversal_is_rejected(self) -> None:
        with TemporaryDirectory() as directory:
            root = Path(directory)
            archive = root / "malicious.tar.gz"
            payload = b"escape"
            with tarfile.open(archive, "w:gz") as bundle:
                member = tarfile.TarInfo("../escape.txt")
                member.size = len(payload)
                bundle.addfile(member, io.BytesIO(payload))
            with self.assertRaisesRegex(ValueError, "unsafe archive member path"):
                build_main_book.safe_extract_tar(archive, root / "output")
            self.assertFalse((root / "escape.txt").exists())

    def test_existing_output_symlink_is_rejected(self) -> None:
        with TemporaryDirectory() as directory:
            root = Path(directory)
            archive = root / "payload.tar.gz"
            payload = b"archive-controlled\n"
            with tarfile.open(archive, "w:gz") as bundle:
                member = tarfile.TarInfo("victim")
                member.size = len(payload)
                bundle.addfile(member, io.BytesIO(payload))
            destination = root / "output"
            destination.mkdir()
            target = destination / "existing.txt"
            target.write_text("original\n", encoding="utf-8")
            (destination / "victim").symlink_to(target)
            with self.assertRaisesRegex(ValueError, "symlink output file"):
                build_main_book.safe_extract_tar(archive, destination)
            self.assertEqual(target.read_text(encoding="utf-8"), "original\n")

    def test_manifest_path_cannot_escape_corpus(self) -> None:
        with TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "escapes corpus root"):
                main_book.safe_corpus_file(Path(directory), "../escape.tex")

    def test_manifest_path_cannot_use_symlink_alias(self) -> None:
        with TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target.tex"
            target.write_text("text", encoding="utf-8")
            (root / "alias.tex").symlink_to(target)
            with self.assertRaisesRegex(ValueError, "symlink in corpus path"):
                main_book.safe_corpus_file(root, "alias.tex")

    def test_published_manifest_proves_full_coverage(self) -> None:
        mainline = validate_data.load_yaml("data/mainline.yaml")
        resources = validate_data.load_yaml("data/resources.yaml")
        manifest = validate_data.load_json("data/main-book-manifest.json")
        self.assertEqual(validate_data.validate_mainline(mainline, manifest, resources), 43)
        self.assertEqual(
            manifest["verification"]["reconstructed_sha256"],
            manifest["source"]["entrypoint_sha256"],
        )
        self.assertEqual(
            sum(item["bytes"] for item in manifest["units"]),
            manifest["source"]["entrypoint_bytes"],
        )

    def test_manifest_gap_is_rejected(self) -> None:
        mainline = validate_data.load_yaml("data/mainline.yaml")
        resources = validate_data.load_yaml("data/resources.yaml")
        manifest = json.loads(
            (validate_data.ROOT / "data/main-book-manifest.json").read_text(encoding="utf-8")
        )
        broken = deepcopy(manifest)
        broken["units"][1]["source_bytes"][0] += 1
        with self.assertRaisesRegex(validate_data.ValidationError, "non-contiguous byte range"):
            validate_data.validate_mainline(mainline, broken, resources)

    def test_runtime_verifier_rejects_unpublished_manifest(self) -> None:
        manifest = validate_data.load_json("data/main-book-manifest.json")
        changed = deepcopy(manifest)
        changed["corpus_id"] = "unpublished"
        with self.assertRaisesRegex(ValueError, "differs from data/main-book-manifest.json"):
            main_book.require_published_manifest(changed)


if __name__ == "__main__":
    unittest.main()
