"""MED-244 : la V1 est dépréciée, le client l'annonce et renvoie vers la V2.

Contrat attendu du module `src/deprecation.py` (à écrire en phase implement) :

- `V2_URL` et `MIGRATION_URL` : les deux liens vers lesquels renvoie tout avertissement ;
- `deprecation_banner_html()` : bandeau HTML, repérable par l'id `deprecation-banner`,
  qui porte les deux liens ;
- `log_deprecation_warning()` : avertissement de démarrage, niveau WARNING, avec les deux liens ;
- le bandeau est rendu par chaque page qui a un `<body>` (accueil, point de livraison) ;
- `main.py` appelle `log_deprecation_warning()` au démarrage.

Les tests ne figent pas le texte (validé à part, FR/EN) : seulement les liens et l'id du bandeau.
"""

import ast
import logging
from pathlib import Path

BANNER_ID = 'id="deprecation-banner"'
MAIN_PY = Path(__file__).resolve().parent.parent / "src" / "main.py"


def test_links_point_to_v2_and_migration_page():
    from deprecation import MIGRATION_URL, V2_URL

    assert V2_URL == "https://www.v2.myelectricaldata.fr"
    assert MIGRATION_URL == "https://myelectricaldata.github.io/myelectricaldata_new/local-client/migration-v1"


def test_banner_html_has_id_and_both_links():
    from deprecation import MIGRATION_URL, V2_URL, deprecation_banner_html

    html = deprecation_banner_html()
    assert BANNER_ID in html
    assert V2_URL in html
    assert MIGRATION_URL in html


def test_startup_warning_is_logged_at_warning_level_with_both_links(caplog):
    from deprecation import MIGRATION_URL, V2_URL, log_deprecation_warning

    with caplog.at_level(logging.DEBUG):
        log_deprecation_warning()

    warnings = [r for r in caplog.records if r.levelno == logging.WARNING]
    assert warnings, "aucun WARNING émis au démarrage"
    text = " ".join(r.getMessage() for r in warnings)
    assert V2_URL in text
    assert MIGRATION_URL in text


def test_index_page_displays_banner():
    from init import CONFIG, DB
    from templates.index import Index

    html = Index(CONFIG, DB).display()
    assert BANNER_ID in html
    # un seul bandeau par page, pas de doublon
    assert html.count(BANNER_ID) == 1


def test_usage_point_page_displays_banner():
    from templates.usage_point import UsagePoint

    html = UsagePoint("pdl1").display()
    assert BANNER_ID in html
    assert html.count(BANNER_ID) == 1


def test_main_calls_startup_warning():
    """main.py est lourd à importer (jobs, uvicorn) : on contrôle l'appel dans l'AST."""
    tree = ast.parse(MAIN_PY.read_text())
    called = {
        node.func.id if isinstance(node.func, ast.Name) else getattr(node.func, "attr", None)
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
    }
    assert "log_deprecation_warning" in called
