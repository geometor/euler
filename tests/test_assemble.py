"""Tests for deterministic Book Codex assembly of Euler's *Solutio facilis* (E325, 1765/1767)."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.euler.assemble import EDITION_SLUG, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / EDITION_SLUG


def test_structure_map_complete_24_folios() -> None:
    """All 24 archival 1767 scans are registered with diplomatic RST and notes."""
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    folios = smap["folios"]
    assert len(folios) == 24
    assert len(smap["units"]) == 5
    assert len(smap["collections"]) == 1
    folios_dir = ED_DIR / "folios"
    for fid in folios:
        assert (folios_dir / f"{fid}.png").is_file(), f"Missing scan {fid}.png"
        assert (folios_dir / f"{fid}.rst").is_file(), f"Missing transcription {fid}.rst"
        assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing notes {fid}.notes.rst"


def test_calibrated_tabula_ii_svgs_contract() -> None:
    """All 9 Tab. II figures are valid 5-layer .euclid-graphic SVGs with zero <script> tags."""
    folios_dir = ED_DIR / "folios"
    expected_layers = ["graphics", "highlights", "elements", "points", "labels"]
    for k in range(1, 10):
        svg_path = folios_dir / f"0024.g{k}.svg"
        assert svg_path.is_file(), f"Missing {svg_path.name}"
        root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
        assert "euclid-graphic" in (root.attrib.get("class") or "")
        assert root.attrib.get("viewBox")
        assert not [el for el in root.iter() if el.tag.endswith("script")]
        layer_ids = [
            el.attrib.get("data-layer")
            for el in root
            if el.tag.endswith("g") and el.attrib.get("data-layer") in expected_layers
        ]
        assert layer_ids == expected_layers, f"{svg_path.name} layers mismatch: {layer_ids}"


def test_assemble_edition_idempotent_zero_diffs() -> None:
    """Dry-run assembly reports audit_ok=True and zero drift against committed docsrc/."""
    res = assemble_edition(REPO_ROOT, write=False)
    assert res["edition"] == EDITION_SLUG
    assert res["audit"]["ok"] is True
    assert res["collections_count"] == 1
    assert len(res["units"]) == 5
    assert res["diffs"] == [], f"Out-of-sync assembled files: {res['diffs']}"
    for u in res["units"]:
        assert u["changed_files"] == [], f"Unit {u['unit']} drifted: {u['changed_files']}"
    # Zero routine diagram PNGs in docsrc unit directories
    for k in range(1, 10):
        assert not list(DOC_BOOK.rglob(f"0024.g{k}.png"))
    # Inverted archival plates present
    assert (DOC_BOOK / "0001.g1.png").is_file()
    assert (DOC_BOOK / "01-four-centers" / "0002.g1.png").is_file()
    assert (DOC_BOOK / "tabula_ii" / "0024.g0.png").is_file()
