"""MED-244 : MyElectricalData V1 est dépréciée, le client l'annonce et renvoie vers la V2."""

import logging

V2_URL = "https://www.v2.myelectricaldata.fr"
MIGRATION_URL = "https://myelectricaldata.github.io/myelectricaldata_new/local-client/migration-v1"

MESSAGE_FR = "MyElectricalData V1 est dépréciée. La passerelle V1 est arrêtée : ce client ne fonctionne plus."
MESSAGE_EN = "MyElectricalData V1 is deprecated. The V1 gateway has been shut down and this client no longer works."


BANNER_STYLE = (
    "background:#b71c1c;color:#fff;padding:12px 16px;font-family:sans-serif;font-size:14px;"
    "line-height:1.5;text-align:center"
)


def _link(url, bold=False):
    """Lien blanc ouvert dans un nouvel onglet."""
    weight = ";font-weight:bold" if bold else ""
    return f'<a style="color:#fff{weight}" href="{url}" target="_blank" rel="noopener">{url}</a>'


def deprecation_banner_html():
    """Bandeau de dépréciation affiché en tête de chaque page de l'interface."""
    return (
        f'<div id="deprecation-banner" style="{BANNER_STYLE}">\n'
        f"<strong>&#9888;&#65039; {MESSAGE_FR}</strong><br>\n"
        f"Passez à la V2 : {_link(V2_URL, bold=True)}\n"
        f"&middot; Guide de migration : {_link(MIGRATION_URL)}<br>\n"
        f"<em>{MESSAGE_EN} Move to V2: {_link(V2_URL)}\n"
        f"&middot; Migration guide: {_link(MIGRATION_URL)}</em>\n"
        "</div>"
    )


def log_deprecation_warning():
    """Avertissement de démarrage (niveau WARNING, FR + EN)."""
    logging.warning(
        "DEPRECATED : %s / %s V2 : %s | Migration : %s",
        MESSAGE_FR,
        MESSAGE_EN,
        V2_URL,
        MIGRATION_URL,
    )
