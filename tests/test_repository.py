from __future__ import annotations

import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts import fetch_arxiv_source, validate_data


class DataValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.concepts = validate_data.load_yaml("data/concepts.yaml")
        cls.resources = validate_data.load_yaml("data/resources.yaml")
        cls.outline = validate_data.load_yaml("data/gtm009-outline.yaml")
        cls.theorems = validate_data.load_yaml("data/theorems.yaml")

    def test_repository_data_is_consistent(self) -> None:
        concept_ids = validate_data.validate_concepts(self.concepts)
        resource_count, urls = validate_data.validate_resources(self.resources, concept_ids)
        locations = validate_data.validate_outline(self.outline)
        theorem_count = validate_data.validate_theorems(self.theorems, concept_ids, locations)
        self.assertGreaterEqual(resource_count, 8)
        self.assertGreaterEqual(theorem_count, 12)
        self.assertEqual(len(locations), 27)
        self.assertTrue(all(url.startswith(("http://", "https://")) for url in urls))

    def test_markdown_links_resolve(self) -> None:
        self.assertGreater(validate_data.validate_markdown_links(), 0)

    def test_malformed_resource_data_is_rejected(self) -> None:
        concept_ids = validate_data.validate_concepts(self.concepts)
        bad_url = deepcopy(self.resources)
        bad_url["resources"][0]["urls"]["canonical"] = "not-a-url"
        with self.assertRaises(validate_data.ValidationError):
            validate_data.validate_resources(bad_url, concept_ids)

        bad_source = deepcopy(self.resources)
        bad_source["resources"][0]["source"] = "not-a-mapping"
        with self.assertRaises(validate_data.ValidationError):
            validate_data.validate_resources(bad_source, concept_ids)

    def test_arxiv_download_manifest(self) -> None:
        resources = fetch_arxiv_source.load_resources()
        sources = fetch_arxiv_source.available_arxiv_sources(resources)
        self.assertTrue(
            {
                "etingof-lie-groups-lie-algebras",
                "geck-lie-algebras-chevalley-groups",
                "hall-elementary-groups-representations",
            }.issubset({item["id"] for item in sources})
        )
        for item in sources:
            self.assertIn("arxiv.org/src/", item["urls"]["source"])
            self.assertTrue(item["source"]["archive_filename"])
            self.assertTrue(item["source"]["entrypoint"])

    def test_download_paths_cannot_escape_destination(self) -> None:
        resources = fetch_arxiv_source.load_resources()
        item = deepcopy(resources["etingof-lie-groups-lie-algebras"])
        item["source"]["archive_filename"] = "../../escaped.tar.gz"
        with TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                fetch_arxiv_source.safe_download_paths(Path(directory), item)


if __name__ == "__main__":
    unittest.main()
