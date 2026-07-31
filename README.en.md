<div align="center">
  <a href="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml">
    <img src="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml/badge.svg" alt="CI" />
  </a>
</div>

<div align="center">

[English](README.en.md) | [简体中文](README.md)

</div>

# Lie Resource

Lie Resource provides a **directly readable, splittable, searchable, and verifiable**
textbook corpus for Lie theory. It is not an Awesome-style link list.

## Canonical textbook

The single canonical book is Meinolf Geck's *A Course on Lie Algebras and Chevalley
Groups*, pinned to arXiv `2404.11472v3`. It starts with non-associative and matrix Lie
algebras, then develops solvable and semisimple structure, root systems, Weyl groups,
highest-weight modules, Chevalley groups, and a bridge to Kac--Moody theory.

| Complete TeX | Main chapters | Numbered sections | Stable units | Completeness |
| ---: | ---: | ---: | ---: | --- |
| 949,527 bytes / 18,531 lines | 4 | 29 | 43 | Reassembled SHA-256 equals the upstream source |

See [`docs/main-book.md`](docs/main-book.md) and
[`data/main-book-manifest.json`](data/main-book-manifest.json) for the full structure.

## Build the complete text with one command

```bash
git clone https://github.com/OmniCAS/Lie-Resource.git
cd Lie-Resource
python -m pip install -e ".[docs]"
python scripts/build_main_book.py
python scripts/main_book.py verify
```

The generated `downloads/main-book/geck-v3/` directory contains the exact upstream TeX,
43 structural TeX units (including front/back matter), searchable projections, and a
manifest with stable IDs, source line ranges, byte ranges, and hashes.

## Read and search

```bash
python scripts/main_book.py list --chapter 4
python scripts/main_book.py show geck-v3.chapter.4.section.3
python scripts/main_book.py path geck-v3.chapter.4.section.3
python scripts/main_book.py search "highest weight" --limit 20
```

Downstream tasks follow Geck unit order by default. Humphreys GTM 9 is the classical
finite-dimensional comparison, Roger Carter's *Lie Algebras of Finite and Affine Type*
is the finite-to-affine extension, and Etingof supplies PBW, enveloping algebras, Lie
groups, and alternative proofs.

## Copyright boundary

The public repository stores the reproducible builder, structural manifest, hashes, and
original documentation. Third-party full text is reconstructed locally from the official
source and is not relicensed under this repository's MIT license. See
[`docs/licensing.md`](docs/licensing.md).
