<div align="center">
  <a href="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml">
    <img src="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml/badge.svg" alt="CI" />
  </a>
</div>

<div align="center">

[English](README.en.md) | [简体中文](README.md)

</div>

# Lie Resource

Lie Resource is OmniCAS's curated collection for learning Lie theory. It uses
Humphreys's *Introduction to Lie Algebras and Representation Theory* (Springer
GTM 9) as a classical roadmap while building a verifiable, machine-readable path
through openly available notes and source files.

The repository provides:

- bibliographic and access information for GTM 9;
- original summaries of Lie algebras, semisimple structure, root systems,
  highest-weight theory, and Chevalley theory;
- a graded index of public or author-posted PDF, TeX, and HTML resources;
- chapter-level alignment between GTM 9 and open alternatives;
- YAML datasets for resources, concepts, and foundational theorems;
- local PDF/OCR/TeX/Markdown processing and quality-control workflows.

## Start here

| Goal | Document |
| --- | --- |
| Understand GTM 9 | [`docs/gtm009.md`](docs/gtm009.md) |
| Follow a study plan | [`docs/learning-path.md`](docs/learning-path.md) |
| Browse the theory map | [`docs/concept-map.md`](docs/concept-map.md) |
| Find open PDF/TeX/HTML | [`docs/open-resources.md`](docs/open-resources.md) |
| Build a text corpus | [`docs/text-processing.md`](docs/text-processing.md) |

## Build locally

```bash
git clone https://github.com/OmniCAS/Lie-Resource.git
cd Lie-Resource
python -m pip install -e ".[docs]"
python -m unittest discover -s tests
python scripts/validate_data.py
mkdocs serve
```

## Copyright boundary

This repository does not mirror full copyrighted textbooks, scans, or unlicensed
OCR/TeX transcriptions. The MIT license covers only original repository content
and code; every third-party resource retains its own terms. See
[`docs/licensing.md`](docs/licensing.md).
