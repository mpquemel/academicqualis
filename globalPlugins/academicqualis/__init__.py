# globalPlugins/academicqualis/__init__.py
import html

import api
import ui
import globalPluginHandler
import scriptHandler
import addonHandler
from scriptHandler import script

from .service import QualisService

addonHandler.initTranslation()


class GlobalPlugin(globalPluginHandler.GlobalPlugin):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = QualisService()

    def terminate(self):
        from .db_manager import _load_shard
        _load_shard.cache_clear()
        super().terminate()

    @script(
        description=_("Checks the Qualis CAPES stratum of the ISSN in the clipboard"),
        category=_("Academic Qualis"),
        gestures=["kb:nvda+shift+q"],
        speakOnDemand=True,
    )
    def script_checkQualis(self, gesture):
        """Toque único: estrato mais recente. Toque duplo: histórico completo."""
        try:
            clipboard_text = api.getClipData()
        except (TypeError, OSError):
            ui.message(_("Clipboard empty or invalid format."))
            return

        repeat_count = scriptHandler.getLastScriptRepeatCount()
        if repeat_count >= 2:
            return

        data, message_status = self.service.query_qualis(clipboard_text)
        if not data:
            ui.message(message_status)
            return

        estratos = data.get("estratos", {})
        periodos = self.service.sort_periods(estratos.keys())
        ultimo_periodo = periodos[-1] if periodos else ""
        ultimo_estrato = estratos.get(ultimo_periodo, _("Not informed"))

        if repeat_count == 0:
            titulo = data.get("titulo") or _("Not informed")
            ui.message(_("Qualis {estrato} ({periodo}), {titulo}").format(
                estrato=ultimo_estrato, periodo=ultimo_periodo or _("Not informed"), titulo=titulo))
            return

        ui.browseableMessage(
            self._build_history_html(data, periodos),
            _("Qualis Capes history"),
            isHtml=True,
            closeButton=True,
            copyButton=True,
        )

    @staticmethod
    def _build_history_html(data, periodos):
        esc = html.escape
        titulo = esc(data.get("titulo", "") or _("Not informed"))
        areas = data.get("areas") or []
        areas_txt = ", ".join(esc(a) for a in areas) if areas else esc(_("Not informed"))

        rows = []
        for periodo in periodos:
            nota = data["estratos"].get(periodo, _("Not informed"))
            rows.append(f"<li>{esc(periodo)}: <strong>{esc(nota)}</strong></li>")

        return (
            f"<h1>{esc(_('Qualis Capes historical report'))}</h1>"
            f"<p><strong>{esc(_('Journal'))}:</strong> {titulo}</p>"
            f"<p><strong>{esc(_('ISSN'))}:</strong> {esc(data.get('issn', ''))}</p>"
            f"<p><strong>{esc(_('Areas'))}:</strong> {areas_txt}</p>"
            f"<h2>{esc(_('Evaluation history'))}</h2>"
            f"<ul>{''.join(rows)}</ul>"
        )
