# GEOMETOR • `euler`

the Swiss mathematician whose 1765 memoir discovered the Euler line connecting the orthocenter, centroid, and circumcenter of every triangle

---

## 1. Repository Identity & Archetype

- **Organization**: `geometor` (`GEOMETOR`)
- **Package**: `geometor.euler` (`src/geometor/euler/`)
- **Archetype**: `codex`
- **Work**: *Solutio facilis problematum quorumdam geometricorum difficillimorum* (E325, Petropoli 1767) — Leonhard Euler
- **Archival Edition**: `resources/solutio_facilis_1765/` (`24` canonical 1767 scans `0001`–`0024`, `9` calibrated *Tab. II* `.euclid-graphic` SVGs `0024.g1..g9.svg`, `3` inverted archival plates `0001.g1.png`, `0002.g1.png`, `0024.g0.png`, assembled via `src/geometor/euler/assemble.py` & `publish assemble`)

---

## 2. Architectural & Editorial Mandates

1. **Python 3.13 & Exact Symbolic Standards**:
   - Every Python module begins with a module docstring followed immediately by `from __future__ import annotations`, built-in generic types (`list`, `dict`, `tuple`, `X | Y`), Google-style docstrings, and an explicit `__all__`.
   - Zero `float` or `sympy.Float` approximations in symbolic geometry constructions.
2. **Digital Scriptorium Codex Discipline (`codex`)**:
   - **Multimodal Scan Vision Over OCR**: Always inspect 300 DPI archival page scans directly via `view_file`; never rely on `pdftotext`, `pypdf`, or embedded OCR text layers for transcription, formulas, or geometric labels.
   - **Strict Content / Code Separation**: Keep `docsrc/solutio_facilis_1765/` (`:layout: book`) dedicated to faithful source transcription, translations, scholarly apparatus, and calibrated `.euclid-graphic` SVGs—never embed executable `py_file` scripts inside historical treatise tracks.
   - **Git Hygiene**: Never commit `.pdf` files or raw raster scan directories (`resources/**/scans/*.png`) to git.

---

## 3. Verification Commands (Offline Sandbox Safe)

```bash
uv run --no-sync pytest
ruff check src tests demos
publish build
```
