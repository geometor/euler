"""Deterministic source-first Book Codex assembler for Euler's *Solutio facilis* (E325, 1765/1767).

Assembles 100% of ``docsrc/solutio_facilis_1765/`` directly from ``resources/solutio_facilis_1765/``
on every ``publish assemble`` invocation:

- Book Root ``.. collection::`` container (``index.rst``) from ``structure_map.json["collections"]``
- Authentic 1767 Latin title page (``title-la.rst``) with inverted vignette (``0001.g1.png``)
- Treatise analytical summary (``summary.rst``)
- All 5 units (``01-four-centers``, ``02-six-distances-euler-line``, ``03-reconstruction-cubic``,
  ``04-collinear-isosceles-casus``, and ``tabula_ii``) across 4 synchronized tracks: ``index.rst``
  (GEOMETOR semantic English with ``:g:`` & ``euclid:`` InterSphinx wiring), ``la.rst``
  (de-paginated 1767 Latin compiled straight from ``folios/0002.rst``–``0024.rst`` with
  ``.. unit-break::`` splitting and cross-folio hyphenation healing), ``summary.rst``, and
  ``notes.rst`` (with deterministic GitHub folio provenance tables).
- All 9 calibrated ``Tab. II`` ``.euclid-graphic`` vector SVGs (``0024.g1.svg``–``0024.g9.svg``)
  and 3 inverted archival raster plates (``0001.g1.png``, ``0002.g1.png``, ``0024.g0.png``).
"""

from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )
except ModuleNotFoundError:
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )

EDITION_SLUG = "solutio_facilis_1765"
GITHUB_BLOB_BASE = (
    "https://github.com/geometor/euler/blob/main/resources/solutio_facilis_1765/folios"
)
UNIT_TRACKS = "English: index | Latin: la | Summary: summary | Notes: notes"
ROOT_TRACKS = "English: index | Latin: title-la | Summary: summary"

_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")

__all__ = ["EDITION_SLUG", "assemble_edition"]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    src_bytes = src.read_bytes()
    if dst.is_file() and dst.read_bytes() == src_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return True


def _invert_plate_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    with tempfile.TemporaryDirectory() as td:
        tmp_out = Path(td) / dst.name
        invert_archival_plate(src, tmp_out)
        new_bytes = tmp_out.read_bytes()
    if dst.is_file() and dst.read_bytes() == new_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(new_bytes)
    return True


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:]:
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
            i += 1
            continue
        break
    body = "\n".join(lines[i:]).strip()
    return meta, body


def _demote_top_headings(blocks: list[str]) -> list[str]:
    """Demote ``===`` title underlines inside folio bodies to ``---`` under the unit title."""
    out: list[str] = []
    for blk in blocks:
        lines = blk.splitlines()
        if len(lines) == 2 and re.fullmatch(r"={3,}", lines[1].strip()):
            out.append(f"{lines[0]}\n{'-' * len(lines[1].strip())}")
        elif (
            len(lines) == 3
            and re.fullmatch(r"={3,}", lines[0].strip())
            and re.fullmatch(r"={3,}", lines[2].strip())
        ):
            out.append(f"{lines[1]}\n{'-' * max(3, len(lines[1].strip()))}")
        else:
            out.append(blk)
    return out


def _normalize_unit_key(raw: str) -> str:
    prefix = f"{EDITION_SLUG}/"
    return raw[len(prefix) :] if raw.startswith(prefix) else raw


def _partition_folios_by_unit(
    folios_dir: Path,
    smap_folios: dict[str, Any],
) -> dict[str, list[FolioRecord]]:
    """Parse ``0002.rst``–``0024.rst`` and split mid-folio ``.. unit-break::`` segments."""
    by_unit: dict[str, list[FolioRecord]] = {}
    for fid in sorted(smap_folios.keys()):
        fmeta = smap_folios[fid]
        if fmeta.get("kind") == "title_page":
            continue
        rst_path = folios_dir / f"{fid}.rst"
        if not rst_path.is_file():
            continue
        rec = parse_folio_rst(rst_path, structure_entry=fmeta)
        current_unit = _normalize_unit_key(str(rec.unit or fmeta.get("unit") or ""))
        segments: list[tuple[str, list[str]]] = []
        buf: list[str] = []
        for blk in rec.body_blocks:
            m_brk = _UNIT_BREAK_RE.match(blk.strip())
            if m_brk:
                if buf:
                    segments.append((current_unit, buf))
                    buf = []
                current_unit = _normalize_unit_key(m_brk.group(1))
            else:
                buf.append(blk)
        if buf:
            segments.append((current_unit, buf))

        for seg_idx, (ukey, seg_blocks) in enumerate(segments):
            seg_rec = replace(
                rec,
                unit=ukey,
                body_blocks=_demote_top_headings(seg_blocks),
                footnote_blocks=rec.footnote_blocks if seg_idx == len(segments) - 1 else [],
            )
            by_unit.setdefault(ukey, []).append(seg_rec)
    return by_unit


def _summarize_folio_note(notes_path: Path, fallback: str = "") -> str:
    if fallback:
        return fallback
    if not notes_path.is_file():
        return "Visually verified 1767 St. Petersburg Academy folio scan."
    txt = notes_path.read_text(encoding="utf-8", errors="ignore")
    for ln in txt.splitlines():
        s = ln.strip()
        if (
            not s
            or s.startswith((":", "..", "=", "-", "~", "^", "+"))
            or re.fullmatch(r"[=\-~^\"+#*]{3,}", s)
        ):
            continue
        if s.startswith(("* ", "- ")):
            s = s[2:].strip()
        if len(s) >= 18 and not s.lower().startswith("folio "):
            return s[:180]
    return "Visually verified 1767 St. Petersburg Academy folio scan."


def _render_provenance_table(
    folios: list[str],
    smap_folios: dict[str, Any],
    folios_dir: Path,
    figures: list[str],
) -> str:
    fig_note_0024 = ", ".join(f"``{f}``" for f in figures) if figures else "—"
    lines = [
        "Folio Audit Trail & Scholarly Provenance",
        "----------------------------------------",
        "",
        (
            "Primary source witness: Leonhard Euler, *Solutio facilis problematum quorumdam "
            "geometricorum difficillimorum* (Eneström **E325**), *Novi Commentarii Academiae "
            "Scientiarum Imperialis Petropolitanae*, Tom. XI pro Anno MDCCLXV (Petropoli: "
            "Typis Academiae Scientiarum, 1767), pp. 103–123, p. 571 *Index*, **Tab. II, "
            "Fig. 1–9** (Internet Archive ``novicommentariac11impe``)."
        ),
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "   :widths: 12 10 24 54",
        "",
        "   * - Folio",
        "     - 1767 p.",
        "     - Calibrated Assets",
        "     - Witness Notes & Archival Links",
    ]
    for fid in folios:
        fmeta = smap_folios.get(fid, {})
        pp = str(fmeta.get("printed_page") or "—")
        if fid == "0002":
            asset_cell = "``0002.g1.png`` (headpiece)"
        elif fid == "0024":
            asset_cell = f"``0024.g0.png``; {fig_note_0024}"
        else:
            asset_cell = "—"
        note_summary = _summarize_folio_note(
            folios_dir / f"{fid}.notes.rst",
            fallback=str(fmeta.get("notes") or ""),
        )
        scan_url = f"{GITHUB_BLOB_BASE}/{fid}.png"
        notes_url = f"{GITHUB_BLOB_BASE}/{fid}.notes.rst"
        rst_url = f"{GITHUB_BLOB_BASE}/{fid}.rst"
        lines.extend(
            [
                f"   * - `{fid} <{scan_url}>`__",
                f"     - {pp}",
                f"     - {asset_cell}",
                f"     - {note_summary} (`folio <{rst_url}>`__ · `notes <{notes_url}>`__)",
            ]
        )
    lines.append("")
    return "\n".join(lines)


def _render_title_la(folios_dir: Path, book_docsrc: Path, *, write: bool) -> list[str]:
    """Assemble ``docsrc/solutio_facilis_1765/title-la.rst`` with inverted 1767 vignette."""
    changed: list[str] = []
    if _invert_plate_if_changed(
        folios_dir / "0001.g1.png", book_docsrc / "0001.g1.png", write=write
    ):
        changed.append("0001.g1.png")

    content = (
        ":type: book_title\n"
        ":layout: book\n"
        ":language: la\n"
        ":title: Solutio facilis problematum quorumdam geometricorum difficillimorum\n"
        ":book_title: Solutio facilis problematum quorumdam geometricorum difficillimorum\n"
        ":book_subtitle: Leonhardus Euler (Petropoli, MDCCLXVII)\n"
        ":author: Leonhardus Euler\n"
        ":folios: 0001, 0002\n"
        ":page: Title, 103\n"
        f":tracks: {ROOT_TRACKS}\n"
        ":excerpt: Original 1767 St. Petersburg Academy Latin title page and copperplate "
        "vignette for Leonhard Euler's Solutio facilis (E325).\n\n"
        ".. _solutio_facilis_1765-title-la:\n\n"
        "Solutio facilis problematum quorumdam geometricorum difficillimorum\n"
        "===================================================================\n\n"
        ".. rubric:: *Novi Commentarii Academiae Scientiarum Imperialis Petropolitanae*, "
        "Tom. XI (Petropoli, MDCCLXVII, pp. 103–123)\n\n"
        ".. container:: title-page\n\n"
        "   | **NOVI COMMENTARII**\n"
        "   | **ACADEMIAE SCIENTIARVM IMPERIALIS PETROPOLITANAE**\n"
        "   | **TOM. XI.**\n"
        "   | *pro Anno MDCCLXV.*\n"
        "   |\n"
        "   | **SOLVTIO FACILIS PROBLEMATVM QVORVMDAM GEOMETRICORVM DIFFICILLIMORVM.**\n"
        "   | *Auctore*\n"
        "   | **L. EVLERO.**\n"
        "   |\n"
        "   | *PETROPOLI*\n"
        "   | TYPIS ACADEMIAE SCIENTIARVM\n"
        "   | **MDCCLXVII.**\n\n"
        ".. picture:: 0001.g1.png\n"
        "   :class: archival-plate\n"
        "   :alt: Copperplate title vignette bearing the motto EN ADDIT FRUCTUS "
        "AETATE RECENTES from Novi Commentarii Tom. XI (1767).\n"
        "   :caption: **Imperial Academy Copperplate Vignette (1767 Title Page, "
        "Folio 0001).** Engraved emblem (*EN · ADDIT · FRUCTUS · ÆTATE · RECENTES :*) "
        "inverted white-on-black for the Nocturnal Codex.\n"
    )
    if _write_if_changed(book_docsrc / "title-la.rst", content, write=write):
        changed.append("title-la.rst")
    return changed


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Assemble ``docsrc/solutio_facilis_1765/`` from ``resources/solutio_facilis_1765/``."""
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root
        else Path(__file__).resolve().parents[3]
    )
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / EDITION_SLUG

    audit = audit_edition_structure(ed_dir)
    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])
    containers: list[dict[str, Any]] = list(smap.get("collections") or [])

    diffs: list[str] = []

    # 1. Declarative .. collection:: Book Root container
    coll_results = sync_collection_containers(book_docsrc, containers, write=write)
    for cr in coll_results:
        if cr.get("changed"):
            diffs.append(str(cr.get("path") or "index.rst"))

    # 2. Latin title page + Book Root summary
    for rel in _render_title_la(folios_dir, book_docsrc, write=write):
        diffs.append(rel)

    root_sum_src = ed_dir / "summaries" / "book_root.rst"
    if root_sum_src.is_file():
        _, sbody = _split_source_meta_and_body(root_sum_src.read_text(encoding="utf-8"))
        rendered_rs = (
            ":type: summary\n"
            ":title: Solutio facilis (1765) — Treatise Summary\n"
            ":layout: book\n"
            ":folios: 0001, 0002, 0023, 0024\n"
            f":tracks: {ROOT_TRACKS}\n\n"
            f"{sbody.strip()}\n"
        )
        if _write_if_changed(book_docsrc / "summary.rst", rendered_rs, write=write):
            diffs.append("summary.rst")

    # 3. Partition primary Latin folio transcriptions across units
    folios_by_unit = _partition_folios_by_unit(folios_dir, smap_folios)

    units_out: list[dict[str, Any]] = []
    svg_copied = 0
    for umeta in smap_units:
        ukey = str(umeta["unit"])
        unit_dir = book_docsrc / ukey
        order_val = int(umeta.get("order") or 1)
        canon_id = str(umeta.get("canonical_id") or ukey)
        crumb = str(umeta.get("breadcrumb_title") or canon_id)
        title_la = str(umeta.get("title_la") or umeta.get("title_en") or ukey)
        pages_str = str(umeta.get("pages") or "")
        folios: list[str] = list(umeta.get("folios") or [])
        folios_csv = ", ".join(folios)
        figures: list[str] = list(umeta.get("figures") or [])
        plates: list[str] = list(umeta.get("archival_plates") or [])
        card_img = str(umeta.get("card_image") or "")
        media_style = str(umeta.get("media_style") or "vector")
        excerpt = str(umeta.get("excerpt") or "")
        anchors_la: list[str] = list(umeta.get("anchors_la") or [])

        changed_files: list[str] = []

        # Sync calibrated 1767 Tab. II SVGs (and prune any stray matching PNG diagrams)
        for svg_name in figures:
            if _copy_if_changed(folios_dir / svg_name, unit_dir / svg_name, write=write):
                svg_copied += 1
                changed_files.append(svg_name)
            stale_png = unit_dir / Path(svg_name).with_suffix(".png").name
            if stale_png.is_file():
                changed_files.append(f"prune:{stale_png.name}")
                if write:
                    stale_png.unlink()

        # Sync inverted archival plates (0002.g1.png headpiece in Part I, 0024.g0.png in Tabula II)
        if ukey == "01-four-centers":
            plates = [*plates, "0002.g1.png"]
        for pl_name in dict.fromkeys(plates):
            if _invert_plate_if_changed(folios_dir / pl_name, unit_dir / pl_name, write=write):
                changed_files.append(pl_name)

        # Track 1: Primary English (GEOMETOR semantic translation) -> index.rst
        en_src = ed_dir / "en" / f"{ukey}.rst"
        if en_src.is_file():
            en_meta, en_body = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            en_body = re.split(r"\n+\.\.\s+toctree::\b", en_body)[0].strip()
            ex = excerpt or en_meta.get("excerpt") or ""
            fm_en = [
                ":layout: book",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_en.append(f":folios: {folios_csv}")
            if pages_str:
                fm_en.append(f":page: {pages_str}")
            fm_en.append(f":tracks: {UNIT_TRACKS}")
            if ex:
                fm_en.append(f":excerpt: {ex}")
            if card_img:
                fm_en.append(f":card_image: {card_img}")
                fm_en.append(f":media_style: {media_style}")
            toc_block = "\n\n.. toctree::\n   :hidden:\n\n   la\n   summary\n   notes\n"
            rendered_en = "\n".join(fm_en) + "\n\n" + en_body + toc_block
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=write):
                changed_files.append("index.rst")

        # Track 2: Diplomatic 1767 Latin compiled straight from folios/<NNNN>.rst -> la.rst
        u_recs = folios_by_unit.get(ukey) or []
        if u_recs:
            raw_la = assemble_unit_folios(
                u_recs,
                edition_slug="",
                heading=title_la,
                canonical_id=canon_id,
                order=order_val,
                track_type="la",
                rst_class="latin-source",
                anchor=anchors_la[0] if anchors_la else "",
                skip_leading_headings=False,
                strip_superseded_pngs=True,
                emit_inline_folios=False,
            )
            _, la_body = _split_source_meta_and_body(raw_la)
            fm_la = [
                ":layout: book",
                ":type: la",
                ":language: la",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_la.append(f":folios: {folios_csv}")
            if pages_str:
                fm_la.append(f":page: {pages_str}")
            fm_la.append(f":tracks: {UNIT_TRACKS}")
            rendered_la = "\n".join(fm_la) + "\n\n" + la_body.strip() + "\n"
            if _write_if_changed(unit_dir / "la.rst", rendered_la, write=write):
                changed_files.append("la.rst")

        # Track 3: Analytical Summary -> summary.rst
        sum_src = ed_dir / "summaries" / f"{ukey}.rst"
        if sum_src.is_file():
            _, sum_body = _split_source_meta_and_body(sum_src.read_text(encoding="utf-8"))
            fm_sum = [
                ":layout: book",
                ":type: summary",
                f":canonical_id: {canon_id} (Summary)",
                ":breadcrumb_title: Summary",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_sum.append(f":folios: {folios_csv}")
            if pages_str:
                fm_sum.append(f":page: {pages_str}")
            fm_sum.append(f":tracks: {UNIT_TRACKS}")
            rendered_sum = "\n".join(fm_sum) + "\n\n" + sum_body.strip() + "\n"
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=write):
                changed_files.append("summary.rst")

        # Track 4: Notes + deterministic GitHub folio provenance table -> notes.rst
        not_src = ed_dir / "notes" / f"{ukey}.rst"
        if not_src.is_file():
            _, not_body = _split_source_meta_and_body(not_src.read_text(encoding="utf-8"))
        else:
            not_title = f"{umeta.get('title_en', ukey)} — Notes"
            not_body = f"{not_title}\n{'=' * len(not_title)}"
        not_body = re.split(r"\n+Folio Audit Trail & Scholarly Provenance\n-+", not_body)[0].strip()
        prov_table = _render_provenance_table(folios, smap_folios, folios_dir, figures)
        fm_not = [
            ":layout: book",
            ":type: notes",
            f":canonical_id: {canon_id} (Notes)",
            ":breadcrumb_title: Notes",
            f":order: {order_val}",
        ]
        if folios_csv:
            fm_not.append(f":folios: {folios_csv}")
        if pages_str:
            fm_not.append(f":page: {pages_str}")
        fm_not.append(f":tracks: {UNIT_TRACKS}")
        rendered_not = "\n".join(fm_not) + "\n\n" + not_body + "\n\n" + prov_table
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=write):
            changed_files.append("notes.rst")

        for cf in changed_files:
            diffs.append(f"{ukey}/{cf}")

        units_out.append(
            {
                "unit": ukey,
                "folios": folios,
                "figures": len(figures),
                "changed_files": changed_files,
            }
        )

    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "svg_copied": svg_copied,
        "diffs": [] if write else diffs,
    }
