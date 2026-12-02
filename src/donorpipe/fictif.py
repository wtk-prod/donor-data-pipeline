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
    """Une personne fictive, avant sa mise en forme pour un formulaire."""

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
    """Renvoyer les couples (code postal, localité) de Wallonie et Bruxelles.

    Le fichier est l'export CSV d'ODWB, tel quel : séparateur « ; » et BOM.
    """
    with open(chemin, encoding="utf-8-sig", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=";")
        return [
            (ligne["column_1"], ligne["column_2"])
            for ligne in lecteur
            if _est_wallonie_ou_bruxelles(ligne)
        ]


def numero_rn(naissance: date, genre: str, hasard: random.Random) -> str:
    """Fabriquer un numéro du Registre national dont la clé est juste.

    Structure et calcul de la clé : document TI000 du Registre national.
    """
    ordre = hasard.randrange(1, 998)
    doit_etre_impair = genre == "M"
    est_impair = ordre % 2 == 1
    if doit_etre_impair != est_impair:
        ordre += 1 if ordre < 997 else -1
    base = f"{naissance:%y%m%d}{ordre:03d}"
    return base + cle_numero_rn(base, naissance.year >= 2000)


def _generer_personne(
    noms: Faker,
    rues: Faker,
    hasard: random.Random,
    adresses: list[tuple[str, str]],
    plus_jeune: date,
    plus_vieux: date,
) -> Personne:
    genre = hasard.choices(["F", "M", "X"], weights=[50, 49, 1])[0]
    if genre == "F":
        prenom = noms.first_name_female()
    elif genre == "M":
        prenom = noms.first_name_male()
    else:
        prenom = noms.first_name()

    jours = hasard.randrange((plus_jeune - plus_vieux).days)
    naissance = plus_vieux + timedelta(days=jours)
    code_postal, localite = hasard.choice(adresses)
    mobile = f"4{hasard.randint(70, 99)}{hasard.randrange(10**6):06d}"

    return Personne(
        genre=genre,
        prenom=prenom,
        nom=noms.last_name(),
        email=noms.unique.safe_email(),
        mobile=mobile,
        naissance=naissance,
        numero_rn=numero_rn(naissance, genre, hasard),
        rue=rues.street_name(),
        maison=str(hasard.randint(1, 250)),
        code_postal=code_postal,
        localite=localite,
    )


def personnes(nombre: int, seed: int) -> list[Personne]:
    """Générer des personnes fictives."""
    noms = Faker("fr_BE")
    noms.seed_instance(seed)
    rues = Faker("fr_FR")
    rues.seed_instance(seed)
    hasard = random.Random(seed)
    adresses = lire_codes_postaux()

    plus_jeune = DATE_REFERENCE.replace(year=DATE_REFERENCE.year - 18)
    plus_vieux = DATE_REFERENCE.replace(year=DATE_REFERENCE.year - 90)

    return [
        _generer_personne(noms, rues, hasard, adresses, plus_jeune, plus_vieux)
        for _ in range(nombre)
    ]
