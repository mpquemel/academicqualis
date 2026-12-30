"""Índice offline do Qualis Capes — somente leitura.

Os shards JSON (`data/db/<prefixo>.json`) são gerados no build do add-on a
partir dos CSVs da Plataforma Sucupira e embarcados no pacote. Em runtime o
add-on apenas lê: nenhuma escrita em disco, nenhuma thread de indexação.
"""
import os
import json
from functools import lru_cache

from logHandler import log

import addonHandler

addonHandler.initTranslation()


@lru_cache(maxsize=8)
def _load_shard(db_dir, prefix):
    """Lê um shard do índice. Cache por (db_dir, prefixo) — não retém instância."""
    path = os.path.join(db_dir, f"{prefix}.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


class DatabaseManager:
    def __init__(self):
        self.db_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "db")

    def get_journal_by_issn(self, issn):
        issn_clean = issn.replace("-", "").strip().upper()
        prefix = issn_clean[:2] if len(issn_clean) >= 2 else "00"
        try:
            shard = _load_shard(self.db_dir, prefix)
        except FileNotFoundError:
            return None
        except (OSError, ValueError) as exc:
            log.error(f"academicqualis: falha ao ler o shard {prefix}.json: {exc}")
            return {"error": _("Failed to read the database.")}
        result = shard.get(issn_clean)
        if not result:
            return None
        return {
            "issn": issn,
            "titulo": result.get("titulo", ""),
            "areas": result.get("areas", []),
            "estratos": result.get("estratos", {}),
        }
