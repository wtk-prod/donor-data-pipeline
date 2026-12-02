"""Outils partagés par les tests."""

from pathlib import Path

import pytest

RELEVE = Path(__file__).resolve().parents[1] / "docs" / "releve_formulaires.md"
ChampReleve = tuple[str, bool]


def _analyser_releve(chemin: Path) -> dict[str, list[ChampReleve]]:
    sections: dict[str, list[ChampReleve]] = {}
    titre_courant: str | None = None

    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        if ligne.startswith("## "):
            titre_courant = ligne[3:].strip()
            sections.setdefault(titre_courant, [])
        elif ligne.startswith("| `") and titre_courant is not None:
            cellules = [c.strip() for c in ligne.strip("|").split("|")]
            champ = cellules[0].strip("`")
            obligatoire = cellules[3] == "oui"
            sections[titre_courant].append((champ, obligatoire))

    return sections


@pytest.fixture(scope="session")
def releve() -> dict[str, list[ChampReleve]]:
    """Lire les tableaux du relevé : (champ, obligatoire) par formulaire."""
    return _analyser_releve(RELEVE)
