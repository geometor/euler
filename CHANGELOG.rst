=========
changelog
=========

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
