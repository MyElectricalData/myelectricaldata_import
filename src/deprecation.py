"""MED-244 : MyElectricalData V1 est dépréciée, le client l'annonce et renvoie vers la V2."""

import logging

V2_URL = "https://www.v2.myelectricaldata.fr"
MIGRATION_URL = "https://myelectricaldata.github.io/myelectricaldata_new/local-client/migration-v1"

MESSAGE_FR = "MyElectricalData V1 est dépréciée. La passerelle V1 est arrêtée : ce client ne fonctionne plus."
MESSAGE_EN = "MyElectricalData V1 is deprecated. The V1 gateway has been shut down and this client no longer works."


def deprecation_banner_html():
    """Bandeau de dépréciation affiché en tête de chaque page de l'interface."""
    return f"""<div id="deprecation-banner" style="background:#b71c1c;color:#fff;padding:12px 16px;font-family:sans-serif;font-size:14px;line-height:1.5;text-align:center">
<strong>&#9888;&#65039; {MESSAGE_FR}</strong><br>
Passez à la V2 : <a style="color:#fff;font-weight:bold" href="{V2_URL}" target="_blank" rel="noopener">{V2_URL}</a>
&middot; Guide de migration : <a style="color:#fff" href="{MIGRATION_URL}" target="_blank" rel="noopener">{MIGRATION_URL}</a><br>
<em>{MESSAGE_EN} Move to V2: <a style="color:#fff" href="{V2_URL}" target="_blank" rel="noopener">{V2_URL}</a>
&middot; Migration guide: <a style="color:#fff" href="{MIGRATION_URL}" target="_blank" rel="noopener">{MIGRATION_URL}</a></em>
</div>"""


def log_deprecation_warning():
    """Avertissement de démarrage (niveau WARNING, FR + EN)."""
    logging.warning(
        "DEPRECATED : %s / %s V2 : %s | Migration : %s",
        MESSAGE_FR,
        MESSAGE_EN,
        V2_URL,
        MIGRATION_URL,
    )
