:navigation: header
:order: 20
:nav_title: About

=====
About
=====

.. rubric:: Extracting Historical Semantic Knowledge & Repurposing It for Exact Symbolic Reasoning

About This Edition
------------------

Primary Digital Scriptorium codex for Leonhard Euler's *Solutio facilis problematum quorumdam geometricorum difficillimorum* (Eneström **E325**, 1765/1767), assembled deterministically from 24 high-resolution scans of the St. Petersburg Academy *editio princeps* (*Novi Commentarii* Tom. XI, pp. 103–123, p. 571 *Index*, **Tab. II, Fig. 1–9**) with all 9 original copperplate diagrams calibrated as interactive ``.euclid-graphic`` vector SVGs, paired with exact symbolic verification in :mod:`geometor.euler` and prosopographical/bibliographic apparatus in :ref:`persons` and :ref:`bibliography`.


The GEOMETOR Mission
--------------------

The GEOMETOR project, directed by **phi ARCHITECT**, is dedicated to the systematic recovery, exact formalization, and dynamic re-expression of foundational geometric and philosophical knowledge:

- **Extracting Historical Semantic Knowledge**: Recovering the deductive structure of classical geometric, axiomatic, and philosophical treatises—elevating verbatim primary prose, primary-source folio scans (``publish folio``), and calibrated ``.euclid-graphic`` diagrams into addressable semantic graphs.
- **Exact Symbolic Grounding (``geometor.model``)**: Anchoring geometric constructions in 100% exact symbolic algebra (``SymPy``) and Rational Trigonometry invariants over closed-form radical fields.
- **Repurposing Knowledge Across Mediums**: Deploying extracted structures across multi-track **Book Codices**, EPUB 3 editions, computable canons, interactive SVG laboratories, and visual broadcasts.

Sources, Provenance & Repository Architecture
---------------------------------------------

- **Python Package**: ``src/geometor/euler/`` (Python 3.13)
- **Codex Edition Track**: ``docsrc/solutio_facilis_1765/`` (``:layout: book``)
- **Edition Structure Map**: ``resources/solutio_facilis_1765/structure_map.json``
- **Archival PDFs & Folios**: ``resources/solutio_facilis_1765/pdfs/`` (parsed via ``publish folio-ingest``)
- **Scholarly Apparatus**: ``resources/persons.json``, ``resources/citations.json``, ``resources/glossary.json``
- **Automated Verification**: ``tests/`` (``pytest`` + ``ruff``) and ``docsrc/`` (``publish build``)
