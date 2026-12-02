"""Générer des personnes fictives."""

import csv
import random
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from faker import Faker
from donorpipe.validite import cle_numero_rn

RACINE = Path(__file__).resolve().parents[2]
CODES_POSTAUX = RACINE / "reference" / "codes_postaux_be.csv"
DATE_REFERENCE = date(2026, 12, 1)
BRUXELLES = "Arrondissement de Bruxelles-Capitale"
PROVINCES_WALLONNES = {
    "Province du Brabant wallon",
    "Province du Hainaut",
    "Province de Liège",
    "Province du Luxembourg",
    "Province de Namur",
}


@dataclass
class Personne:
    """Une personne fictive, avant mise en forme via formulaire."""

    genre: str
    prenom: str
    nom: str
    email: str
    mobile: str
    naissance: date
    numero_rn: str
    rue: str
    maison: str
    code_postal: str
    localite: str




def _est_wallonie_ou_bruxelles(ligne: dict[str, str]) -> bool:
    return (
        ligne["province"] in PROVINCES_WALLONNES
        or ligne["arrondissement"] == BRUXELLES
    )


def lire_codes_postaux(chemin: Path = CODES_POSTAUX) -> list[tuple[str, str]]:
    with open(chemin, encoding="utf-8-sig", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=";")
        return [
            (ligne["column_1"], ligne["column_2"])
            for ligne in lecteur
            if _est_wallonie_ou_bruxelles(ligne)
        ]


def numero_rn(naissance: date, genre: str, hasard: random.Random) -> str:
    """Fabriquer un numéro du Registre national dont la clé est juste. 
    cf. doc officel SPF intérieur (IBZ), le numéro d'id"""
    ordre = hasard.randrange(1, 998)
    doit_etre_impair = genre == "M"
    est_impair = ordre % 2 == 1

    if doit_etre_impair and not est_impair:
        ordre += 1 if ordre < 997 else -1
    elif not doit_etre_impair and est_impair:
        ordre += 1 if ordre < 997 else -1

    base = f"{naissance:%y%m%d}{ordre:03d}"
    return base + cle_numero_rn(base, naissance.year >= 2000)
