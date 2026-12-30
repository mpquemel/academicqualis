"""Headless tests for the academicqualis NVDA add-on."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
sys.path.insert(0, str(ADDON_DIR / "globalPlugins"))
sys.path.insert(0, str(ADDON_DIR / "globalPlugins" / "academicqualis"))


def test_import_addon():
    import academicqualis  # noqa: F401

    assert hasattr(academicqualis, "GlobalPlugin")


def test_plugin_instantiates():
    from academicqualis import GlobalPlugin

    gp = GlobalPlugin()
    assert gp is not None
    gp.terminate()


def test_issn_validation():
    from academicqualis.service import QualisService

    svc = QualisService()
    # A real ISSN present in the bundled index (valid check digit).
    assert svc.extract_issn("revista 0425-3442 teste") == "0425-3442"
    assert svc.extract_issn("04253442") == "0425-3442"
    # Invalid check digit must be rejected.
    assert svc.extract_issn("1234-5678") is None
    assert svc.extract_issn("nenhum número") is None
    assert svc.extract_issn("") is None


def test_database_reads_shards():
    from academicqualis.db_manager import DatabaseManager

    db = DatabaseManager()
    entry = db.get_journal_by_issn("0425-3442")
    assert entry is not None
    assert entry["issn"].replace("-", "") == "04253442"
    assert isinstance(entry.get("estratos"), dict)
    assert db.get_journal_by_issn("0000-0000") is None


def test_docs_exist_for_all_locales():
    doc_dir = ADDON_DIR / "doc"
    langs = [d.name for d in doc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        assert (doc_dir / lang / "readme.md").is_file(), lang
        assert (doc_dir / lang / "readme.html").is_file(), lang


def test_locales_have_po_mo_and_manifest():
    loc_dir = ADDON_DIR / "locale"
    langs = [d.name for d in loc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        base = loc_dir / lang
        assert (base / "LC_MESSAGES" / "nvda.po").is_file(), lang
        assert (base / "LC_MESSAGES" / "nvda.mo").is_file(), lang
        assert (base / "manifest.ini").is_file(), lang
