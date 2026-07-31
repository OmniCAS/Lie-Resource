# Contributing

Contributions are welcome through issues and pull requests.

## What belongs here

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
mkdocs build --strict
```

Use concise, verifiable descriptions. Distinguish "free to read" from "licensed for
redistribution".
