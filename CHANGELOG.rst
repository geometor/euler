=========
changelog
=========


0.3.0 (2026-12-12)
------------------

- **Apparatus & Concordance v2 Separation**: Upgraded ``resources/concordance.json`` to ``geometor.concordance.v2`` with untruncated cross-corpus dialogue entries, separated authorial bibliography (<= 1765) cleanly from contemporary/subsequent concordance, assembled book-scoped Back Matter (``solutio_facilis_1765/{people,bibliography,concordance}/``), and stamped commit-verified provenance across HTML, EPUB 3, and Print PDF releases.


0.2.2 (2026-12-08)
------------------

- **fixed**: Scrubbed residual reading-track folio leaks in ``resources/solutio_facilis_1765/`` (``structure_map.json``, ``en/tabula_ii.rst``), removed redundant inline rubric/heading leads, and verified zero-diff ``publish assemble --check`` and clean HTML + EPUB 3.

0.2.1 (2026-12-06)
------------------

- **Publication-Grade Title & Track-Language Parity**: Verified all 24 1767 *Novi Commentarii* Tom. XI scans (``0001``–``0024``), removing invented ``Pars I–IV`` Latin divisions and modern anachronistic English headings (``Quadrances``, ``The Euler Line``) in favor of Euler's authentic continuous section ranges (``§§ 1–9``, ``§§ 10–18``, ``§§ 19–24``, ``§§ 25–34``, and ``Tabula II et Index Commentariorum`` / ``Plate II & Index``), moving all topical commentary cleanly into ``:excerpt:`` collection cards, ``summary.rst``, and ``notes.rst``.
- **Provenance Colophon & Hygiene**: Upgraded ``src/geometor/euler/assemble.py`` to emit compact ``.. container:: provenance-colophon`` blocks via ``render_provenance_colophon``, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, fixed pagination ``pp. 114–118`` → ``pp. 114–117`` and raw LaTeX in ``summaries/tabula_ii.rst``, and added ``tests/test_title_parity.py``.
- **Verification**: Passed ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (112/112 badges resolved), ``pytest`` (12 passed), ``ruff`` (``0`` issues), title-parity validation (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.2.0 (2026-12-01)
------------------

- **Archival 1767 Primary-Source Folio Edition & Tabula II Vector Calibration**: Ingested all 24 canonical high-resolution scans (``0001``–``0024``) from the St. Petersburg Academy *editio princeps* (*Novi Commentarii* Tom. XI pro Anno MDCCLXV, Petropoli 1767, pp. 103–123, p. 571 *Index*, **Tab. II, Fig. 1–9**), audited page-by-page via multimodal scan vision into diplomatic Latin ``<NNNN>.rst`` + philological ``<NNNN>.notes.rst`` (recovering omitted formulas in §§ 14 & 17 and documenting 1767 compositorial slips).
- **Calibrated Original Copperplate Graphics & Inverted Archival Plates**: Calibrated all 9 original 1767 *Tabula II* diagrams as interactive 5-layer ``.euclid-graphic`` vector SVGs (``0024.g1.svg``–``0024.g9.svg``, 99.2%–100.0% stroke-to-ink overlap) wired to live ``:g:`` tags across the English track, plus 3 inverted archival raster plates (``0001.g1.png`` Academy vignette, ``0002.g1.png`` p. 103 floral headpiece, and ``0024.g0.png`` full *Tabula II* folding copperplate).
- **Deterministic Source-First Codex & Collection Assembly**: Added ``src/geometor/euler/assemble.py``, ``resources/solutio_facilis_1765/structure_map.json`` (including declarative Book Root ``.. collection::`` container and new ``tabula_ii`` unit with authentic 1767 *Index Commentariorum*), GitHub folio provenance tables on every ``notes.rst``, live ``docsrc/sources/_stats.rst.inc`` emission, and ``tests/test_assemble.py``.

0.1.2 (2026-12-01)
------------------

- **changed**: Refine Book Codex collection navigation (removing contrived manual TOCs while preserving authentic historical printed tables of contents), enrich collection cards with curated plain-text ``:excerpt:`` descriptions and representative ``:card_image:`` graphics, and wire Euclid references to canonical ``geometor/euclid`` InterSphinx records via ``publish v0.11.0``.

0.1.1 (2026-11-30)
------------------

- Migrated all 48 inline ``.. folio::`` directives across ``docsrc/solutio_facilis_1765/`` into frontmatter ``:folio:`` / ``:folios:`` provenance metadata for the Book Codex bottom folio bar, healing cross-folio hyphenated Latin words (``atque`` in § 19 and ``triangulum`` in § 27) and mid-sentence breaks.
- Added treatise-level analytical summary ``docsrc/solutio_facilis_1765/summary.rst`` (``:layout: book``) and wired ``Summary`` into the title-page track switcher.
- Fixed Ruff import-ordering and line-length formatting in ``src/geometor/euler/``.

0.1.0 (2026-11-15)
------------------

- Initialize ``geometor.euler`` (codex archetype): the Swiss mathematician whose 1765 memoir discovered the Euler line connecting the orthocenter, centroid, and circumcenter of every triangle.
