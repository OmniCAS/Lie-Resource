# Contributing

Contributions are welcome through issues and pull requests.

## What belongs here

- Reproducible textbook corpus builders, stable unit manifests, and source-integrity checks.
- Original study notes, concept maps, cross-reference tables, and examples.
- Metadata and links for official, author-posted, or clearly licensed resources.
- Small scripts that validate, download, or transform resources for private study.
- Corrections with a precise source citation.

## What must not be committed

- Copyrighted textbooks or scans without explicit redistribution permission.
- Full-book OCR or LaTeX transcriptions whose license is unclear.
- Access tokens, institutional credentials, personal paths, or downloaded archives.
- Claims that an arXiv source archive is open source unless its license says so.

## Resource metadata

Add resources to `data/resources.yaml`. Every entry must include a stable `id`, title,
author list, access status, reuse status, and at least one canonical URL. Run:

```bash
ruff check scripts tests
python -m unittest discover -s tests
python scripts/validate_data.py
python scripts/build_main_book.py
python scripts/main_book.py verify
mkdocs build --strict
```

Use concise, verifiable descriptions. Distinguish "free to read" from "licensed for
redistribution".

## Canonical textbook changes

`data/mainline.yaml` declares exactly one canonical book. Changing its source or version
requires all of the following:

1. pin the upstream version and archive SHA-256;
2. run `python scripts/build_main_book.py --refresh-manifest`;
3. run `python scripts/main_book.py verify`;
4. prove that all generated TeX units reconstruct the complete upstream entrypoint;
5. update the learning path and cross-reference map.

Adding links or research notes alone does not qualify as adding a resource.
