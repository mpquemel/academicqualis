import re

import addonHandler

from .db_manager import DatabaseManager

addonHandler.initTranslation()


class QualisService:
    """Extrai o ISSN do texto (validação Módulo 11) e consulta o índice."""

    _ISSN_RE = re.compile(r"(?<![\dA-Za-z-])(\d{4})-?(\d{3}[\dxX])(?![\dA-Za-z-])")

    def __init__(self):
        self.db = DatabaseManager()

    @staticmethod
    def _valid_check_digit(issn8):
        """Dígito verificador ISO 3297 (pesos 8..2; resto 0 -> 0, resto 1 -> X)."""
        total = sum(int(d) * w for d, w in zip(issn8[:7], range(8, 1, -1)))
        rem = total % 11
        check = 0 if rem == 0 else 11 - rem
        expected = "X" if check == 10 else str(check)
        return issn8[7].upper() == expected

    def extract_issn(self, text):
        """Primeiro ISSN válido encontrado no texto, normalizado XXXX-XXXX."""
        if not text:
            return None
        for match in self._ISSN_RE.finditer(text):
            digits = match.group(1) + match.group(2)
            if self._valid_check_digit(digits):
                return f"{digits[:4]}-{digits[4:].upper()}"
        return None

    @staticmethod
    def sort_periods(periods):
        """Ordena períodos ("2010-2012") numericamente, não lexicamente."""
        def key(p):
            years = re.findall(r"\d+", p)
            return tuple(int(y) for y in years) or (0,)
        return sorted(periods, key=key)

    def query_qualis(self, text_input):
        issn = self.extract_issn(text_input)
        if not issn:
            return None, _("No valid ISSN found in the clipboard.")

        data = self.db.get_journal_by_issn(issn)
        if data and "error" in data:
            return None, data["error"]

        if not data:
            return None, _("ISSN {issn} not found in the Qualis database.").format(issn=issn)

        return data, "ok"
