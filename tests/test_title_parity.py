"""Publication-grade title parity, underline, and hygiene tests for Euler's *Solutio facilis*."""

from __future__ import annotations

import re
from pathlib import Path

from geometor.euler.assemble import EDITION_SLUG

REPO_ROOT = Path(__file__).resolve().parents[1]
DOC_BOOK = REPO_ROOT / "docsrc" / EDITION_SLUG
RES_FOLIOS = REPO_ROOT / "resources" / EDITION_SLUG / "folios"

_UNDERLINE_RE = re.compile(r"^([=\-~^\"+#*`])\1{2,}$")
_META_LINE_RE = re.compile(r"^:([a-zA-Z0-9_-]+):\s*(.*)$")

_FORBIDDEN_TITLE_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bPars\s+[IVX]+\b"),
    re.compile(r"\bCaput\s+[IVX]+\b"),
    re.compile(r"\bQuadrances?\b", re.IGNORECASE),
    re.compile(r"\bEuler\s+Line\b", re.IGNORECASE),
    re.compile(r"\bLinea\s+Euleriana\b", re.IGNORECASE),
    re.compile(r"\bAI\s+SUMMARY\b"),
    re.compile(r"\bTRANSLATION\s+NOTES\b"),
    re.compile(r":math:"),
    re.compile(r"\((?:1765|1767|E325|p\.\s*571)\b"),
    re.compile(r"\bLatina\b"),
)


def _parse_frontmatter(text: str) -> dict[str, str]:
    meta: dict[str, str] = {}
    for line in text.splitlines():
        s = line.strip()
        if not s:
            if meta:
                break
            continue
        m = _META_LINE_RE.match(s)
        if m:
            meta[m.group(1)] = m.group(2).strip()
        else:
            break
    return meta


def _extract_headings(text: str) -> list[tuple[str, str, int]]:
    """Return ``(title_text, underline_char, line_no)`` for every RST heading."""
    lines = text.splitlines()
    headings: list[tuple[str, str, int]] = []
    i = 0
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        if (
            i + 2 < n
            and _UNDERLINE_RE.match(s)
            and lines[i + 1].strip()
            and _UNDERLINE_RE.match(lines[i + 2].strip())
            and lines[i + 2].strip()[0] == s[0]
        ):
            title = lines[i + 1].strip()
            assert len(s) >= len(title), f"Short overline at line {i + 1}: {title!r}"
            assert len(lines[i + 2].strip()) >= len(title), (
                f"Short underline at line {i + 3}: {title!r}"
            )
            headings.append((title, s[0], i + 2))
            i += 3
            continue
        if (
            i + 1 < n
            and s
            and not s.startswith((":", ".."))
            and _UNDERLINE_RE.match(lines[i + 1].strip())
        ):
            ul = lines[i + 1].strip()
            assert len(ul) >= len(s), (
                f"Short underline at line {i + 2}: {s!r} ({len(ul)} < {len(s)})"
            )
            headings.append((s, ul[0], i + 1))
            i += 2
            continue
        i += 1
    return headings


def test_book_root_titles_match_1765_primary_witness() -> None:
    """Book root EN, Latin title page, and summary carry authentic 1765/1767 titles."""
    expected = {
        DOC_BOOK / "index.rst": "An Easy Solution of Certain Very Difficult Geometric Problems",
        DOC_BOOK / "title-la.rst": (
            "Solutio facilis problematum quorumdam geometricorum difficillimorum"
        ),
        DOC_BOOK / "summary.rst": (
            "Summary — An Easy Solution of Certain Very Difficult Geometric Problems"
        ),
    }
    for path, title in expected.items():
        text = path.read_text(encoding="utf-8")
        meta = _parse_frontmatter(text)
        headings = _extract_headings(text)
        assert headings, f"No heading found in {path}"
        h1 = headings[0][0]
        assert h1 == title, f"{path.name}: expected H1 {title!r}, got {h1!r}"
        assert meta.get("title") == title, f"{path.name}: :title: mismatch {meta.get('title')!r}"


def test_unit_tracks_authentic_paragraph_span_title_parity() -> None:
    """All five units use Euler's authentic 1767 section spans (§§ 1–34) and Plate II parity."""
    expected_units: dict[str, dict[str, str]] = {
        "01-four-centers": {
            "index.rst": "Sections 1–9",
            "la.rst": "§§ 1–9",
            "summary.rst": "Summary — Sections 1–9",
            "notes.rst": "Notes — Sections 1–9",
        },
        "02-six-distances-euler-line": {
            "index.rst": "Sections 10–18",
            "la.rst": "§§ 10–18",
            "summary.rst": "Summary — Sections 10–18",
            "notes.rst": "Notes — Sections 10–18",
        },
        "03-reconstruction-cubic": {
            "index.rst": "Sections 19–24",
            "la.rst": "§§ 19–24",
            "summary.rst": "Summary — Sections 19–24",
            "notes.rst": "Notes — Sections 19–24",
        },
        "04-collinear-isosceles-casus": {
            "index.rst": "Sections 25–34",
            "la.rst": "§§ 25–34",
            "summary.rst": "Summary — Sections 25–34",
            "notes.rst": "Notes — Sections 25–34",
        },
        "tabula_ii": {
            "index.rst": "Plate II & Index",
            "la.rst": "Tabula II et Index Commentariorum",
            "summary.rst": "Summary — Plate II & Index",
            "notes.rst": "Notes — Plate II & Index",
        },
    }

    # Verify final memoir section on folio 0022 is § 34
    folio_22 = (RES_FOLIOS / "0022.rst").read_text(encoding="utf-8")
    assert "34\\." in folio_22

    for unit_slug, tracks in expected_units.items():
        for fname, exp_title in tracks.items():
            path = DOC_BOOK / unit_slug / fname
            text = path.read_text(encoding="utf-8")
            meta = _parse_frontmatter(text)
            headings = _extract_headings(text)
            assert headings, f"No heading in {path}"
            h1 = headings[0][0]
            assert h1 == exp_title, f"{unit_slug}/{fname}: expected H1 {exp_title!r}, got {h1!r}"
            assert meta.get("title") == exp_title, (
                f"{unit_slug}/{fname}: expected :title: {exp_title!r}, got {meta.get('title')!r}"
            )


def test_no_anachronisms_invented_parts_or_short_underlines() -> None:
    """Zero invented Pars/Caput headers, anachronisms, :math: in H1, or short RST underlines."""
    for rst_path in sorted(DOC_BOOK.rglob("*.rst")):
        rel_parts = rst_path.relative_to(DOC_BOOK).parts
        if rel_parts[0] in {"people", "bibliography", "concordance", "sources"}:
            continue
        text = rst_path.read_text(encoding="utf-8")
        meta = _parse_frontmatter(text)
        headings = _extract_headings(text)
        assert headings, f"Missing heading in {rst_path}"
        h1 = headings[0][0]

        fields_to_check = [
            ("H1", h1),
            (":title:", meta.get("title", "")),
            (":breadcrumb_title:", meta.get("breadcrumb_title", "")),
        ]
        # Primary EN and LA tracks must also keep subheadings free of anachronistic labels
        if rst_path.name in ("index.rst", "la.rst") and rst_path.parent != DOC_BOOK:
            for sub_title, _ul, _ln in headings[1:]:
                fields_to_check.append(("H2+", sub_title))

        for label, value in fields_to_check:
            for pat in _FORBIDDEN_TITLE_PATTERNS:
                assert not pat.search(value), (
                    f"{rst_path.relative_to(REPO_ROOT)} {label} matched forbidden {pat.pattern}: "
                    f"{value!r}"
                )


def test_provenance_colophon_and_sources_hygiene() -> None:
    """Unit notes use compact provenance-colophon and docsrc/sources/_stats.rst.inc stays absent."""
    assert not (REPO_ROOT / "docsrc" / "sources" / "_stats.rst.inc").exists()
    for notes_path in sorted(DOC_BOOK.glob("*/notes.rst")):
        text = notes_path.read_text(encoding="utf-8")
        assert ".. container:: provenance-colophon" in text, f"Missing colophon in {notes_path}"
        assert "Folio Audit Trail" not in text, f"Legacy audit table found in {notes_path}"
