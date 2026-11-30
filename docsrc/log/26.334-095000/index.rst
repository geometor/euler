:date: 26.334-095000
:author: phiarchitect
:type: log
:categories: codex, polish
:tags: folios, summary, audit

==============================================================
Wave 2 Codex Purity & Footer-Bar Folio Provenance (v0.1.1)
==============================================================

Migrated all 48 inline ``.. folio::`` directives across the four chapters (English and Latin tracks) of *Solutio facilis* (1765) into ``:folio:`` / ``:folios:`` frontmatter metadata for the Book Codex bottom provenance bar:

- Healed both cross-folio split Latin words (``at-`` + ``que`` -> ``atque`` in ``03-reconstruction-cubic/la.rst``, ``triangu-`` + ``lum`` -> ``triangulum`` in ``04-collinear-isosceles-casus/la.rst``) and seamless mid-sentence folio boundaries.
- Authored the treatise-level synopsis ``docsrc/solutio_facilis_1765/summary.rst`` (``:layout: book``) and exposed ``Summary`` on the book title track switcher.
- Cleaned Ruff formatting in ``src/geometor/euler/`` and bumped ``geometor.euler`` to ``0.1.1``.
