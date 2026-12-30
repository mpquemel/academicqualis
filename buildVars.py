# -*- coding: UTF-8 -*-
"""Build customizations for the academicqualis NVDA add-on (AddonTemplate layout)."""

from site_scons.site_tools.NVDATool.typings import AddonInfo, BrailleTables, SymbolDictionaries, SpeechDictionaries
from site_scons.site_tools.NVDATool.utils import _

addon_info = AddonInfo(
    addon_name="academicqualis",
    addon_summary=_('Academic Qualis Checker'),
    addon_description=_('Quickly check the Qualis Capes stratum of scientific journals via ISSN, directly from the clipboard.'),
    addon_version="1.0.0",
    addon_changelog=_('Initial release.\nISSN-based Qualis Capes query.\nSingle-tap for latest stratum (with evaluation period), double-tap for full history.\nBuilt-in Qualis 2010-2024 database (2021-2024 complete).'),
    addon_author="Melhym Quemel <mpquemel@gmail.com>",
    addon_url="https://github.com/mpquemel/academicqualis",
    addon_sourceURL="https://github.com/mpquemel/academicqualis",
    addon_docFileName="readme.html",
    addon_minimumNVDAVersion="2026.1",
    addon_lastTestedNVDAVersion="2026.3.3",
    addon_updateChannel=None,
    addon_license="GPL 2",
    addon_licenseURL="https://www.gnu.org/licenses/gpl-2.0.html",
)

pythonSources: list[str] = [
    "addon/globalPlugins/academicqualis/*.py",
]

i18nSources: list[str] = pythonSources + ["buildVars.py"]

excludedFiles: list[str] = [
    "**/__pycache__/*",
    "**/*.pyc",
    "**/*.pyo",
    "**/*.pot",
    "**/*.tmp",
    "**/.DS_Store",
]

baseLanguage: str = "en"

markdownExtensions: list[str] = [
    "markdown.extensions.tables",
    "markdown.extensions.toc",
    "markdown.extensions.nl2br",
    "markdown.extensions.extra",
]

brailleTables: BrailleTables = {}
symbolDictionaries: SymbolDictionaries = {}
speechDictionaries: SpeechDictionaries = {}
