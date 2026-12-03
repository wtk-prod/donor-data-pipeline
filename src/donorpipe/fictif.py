"""Générer des exports fictifs des trois formulaires publics.

Les colonnes viennent du relevé du chapitre 1 (docs/releve_formulaires.md).
"""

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
COLONNES_DONS = [
    "type_don",
    "montant",
    "is_company",
    "company_name",
    "be_legal_form",
    "be_company_number",
    "email",
    "civility",
    "lastname",
    "firstname",
    "donator_address1",
    "donator_address22",
    "zip",
    "donator_address3",
    "city",
    "country",
    "phone",
    "birthdate",
    "be_registration_number",
    "optin_all",
]
COLONNES_PETITION = [
    "email",
    "prenom",
    "nom",
    "civilite",
    "mobile",
    "date_naissance",
    "subscribe",
]
COLONNES_NEWSLETTER = [
    "civilite",
    "email",
    "prenom",
    "nom",
    "mobile",
    "code_postal",
    "pays",
]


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


def montant(type_don: str, hasard: random.Random) -> int:
    """Tirer un montant proposé, ou parfois un montant libre."""
    if type_don == "one-off":
        proposes = [40, 60, 100, 200]
        maximum = 500
    else:
        proposes = [9, 12, 15, 35]
        maximum = 50

    if hasard.random() < 0.8:
        return hasard.choice(proposes)
    return hasard.randint(1, maximum)


def parfois(valeur: str, part: float, hasard: random.Random) -> str:
    """Renvoyer la valeur pour une part des personnes, sinon une chaîne vide.

    Sert aux champs facultatifs : tout le monde ne les remplit pas.
    """
    if hasard.random() < part:
        return valeur
    return ""


def mobile_belge(chiffres: str) -> str:
    """Écrire un mobile comme une personne le tape : 0470 12 34 56."""
    return f"0{chiffres[:3]} {chiffres[3:5]} {chiffres[5:7]} {chiffres[7:]}"


def _formater_don(
    p: Personne, civilites: dict[str, str], hasard: random.Random
) -> dict:
    type_don = hasard.choice(["one-off", "regular"])
    optin = "1" if hasard.random() < 0.7 else "0"
    return {
        "type_don": type_don,
        "montant": montant(type_don, hasard),
        "is_company": "0",
        "company_name": "",
        "be_legal_form": "",
        "be_company_number": "",
        "email": p.email,
        "civility": civilites[p.genre],
        "lastname": p.nom,
        "firstname": p.prenom,
        "donator_address1": p.rue,
        "donator_address22": p.maison,
        "zip": p.code_postal,
        "donator_address3": "",
        "city": p.localite,
        "country": "BE",
        "phone": parfois(mobile_belge(p.mobile), 0.6, hasard),
        "birthdate": parfois(f"{p.naissance:%d/%m/%Y}", 0.4, hasard),
        "be_registration_number": parfois(p.numero_rn, 0.2, hasard),
        "optin_all": optin,
    }


def lignes_dons(gens: list[Personne], hasard: random.Random) -> list[dict]:
    """Mettre chaque personne au format du formulaire de don."""
    civilites = {"F": "Mme", "M": "M", "X": "X"}
    return [_formater_don(p, civilites, hasard) for p in gens]


def ecrire_csv(
    chemin: Path,
    colonnes: list[str],
    lignes: list[dict[str, object]],
) -> None:
    """Écrire les lignes dans un fichier CSV, avec une ligne d'en-tête."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=colonnes)
        ecrivain.writeheader()
        ecrivain.writerows(lignes)


def mobile_international(chiffres: str) -> str:
    """Écrire un mobile au format du libellé de la newsletter."""
    return f"+32 {chiffres[:3]} {chiffres[3:6]} {chiffres[6:]}"


def _ligne_petition(
    p: Personne,
    civilites: dict[str, str],
    hasard: random.Random,
) -> dict[str, object]:
    subscribe = "oui" if hasard.random() < 0.6 else "non"
    return {
        "email": p.email,
        "prenom": p.prenom,
        "nom": p.nom,
        "civilite": civilites[p.genre],
        "mobile": parfois(f"+32{p.mobile}", 0.5, hasard),
        "date_naissance": f"{p.naissance:%d/%m/%Y}",
        "subscribe": subscribe,
    }


def lignes_petition(
    gens: list[Personne],
    hasard: random.Random,
) -> list[dict[str, object]]:
    """Mettre chaque personne au format du formulaire de pétition."""
    civilites = {"F": "Mme", "M": "M.", "X": "Autre"}
    return [_ligne_petition(p, civilites, hasard) for p in gens]


def _ligne_newsletter(
    p: Personne,
    civilites: dict[str, str],
    hasard: random.Random,
) -> dict[str, object]:
    return {
        "civilite": civilites[p.genre],
        "email": p.email,
        "prenom": p.prenom,
        "nom": p.nom,
        "mobile": parfois(mobile_international(p.mobile), 0.4, hasard),
        "code_postal": parfois(p.code_postal, 0.7, hasard),
        "pays": "Belgique",
    }


def lignes_newsletter(
    gens: list[Personne],
    hasard: random.Random,
) -> list[dict[str, object]]:
    """Mettre chaque personne au format du formulaire de newsletter."""
    civilites = {"F": "Femme", "M": "Homme", "X": "Autre"}
    return [_ligne_newsletter(p, civilites, hasard) for p in gens]


ERREURS = {
    "dons": {
        "obligatoire vide": ["email", "lastname", "firstname", "zip", "city"],
        "e-mail invalide": ["email"],
        "téléphone invalide": ["phone"],
        "date invalide": ["birthdate"],
        "numéro RN invalide": ["be_registration_number"],
        "localité incohérente": ["city"],
    },
    "petition": {
        "obligatoire vide": ["email", "prenom", "nom", "date_naissance"],
        "e-mail invalide": ["email"],
        "téléphone invalide": ["mobile"],
        "date invalide": ["date_naissance"],
        "doublon": ["email"],
    },
    "newsletter": {
        "obligatoire vide": ["email", "prenom", "nom"],
        "e-mail invalide": ["email"],
        "téléphone invalide": ["mobile"],
        "code postal inconnu": ["code_postal"],
        "doublon": ["email"],
    },
}
PART_ERREURS = 0.02


def abimer(
    type_erreur: str, ligne: dict, colonne: str, hasard: random.Random
) -> str:
    """Renvoyer la valeur de la colonne, abîmée selon le type d'erreur."""
    valeur = ligne[colonne]
    if type_erreur == "obligatoire vide":
        return ""
    if type_erreur == "e-mail invalide":
        return valeur.replace("@", " @")
    if type_erreur == "téléphone invalide":
        return valeur + "9"
    if type_erreur == "date invalide":
        jour, mois, annee = valeur.split("/")
        return f"{annee}-{mois}-{jour}"
    if type_erreur == "numéro RN invalide":
        cle = (int(valeur[9:]) + hasard.randint(1, 3)) % 100
        return f"{valeur[:9]}{cle:02d}"
    if type_erreur == "localité incohérente":
        adresses = lire_codes_postaux()
        du_code = {v for c, v in adresses if c == ligne["zip"]}
        return hasard.choice([v for c, v in adresses if v not in du_code])
    if type_erreur == "code postal inconnu":
        return "0999"
    raise ValueError(f"type d'erreur inconnu : {type_erreur}")


def injecter_erreurs(
    nom: str, lignes: list[dict], hasard: random.Random
) -> list[dict]:
    """Abîmer quelques lignes et renvoyer la liste des erreurs injectées.

    Une ligne reçoit au plus une erreur. Une erreur de format ne touche
    qu'une valeur remplie.
    """
    nombre = round(len(lignes) * PART_ERREURS)
    touchees = set()
    anomalies = []
    for type_erreur, colonnes in ERREURS[nom].items():
        for _ in range(nombre):
            colonne = hasard.choice(colonnes)
            candidates = [
                i
                for i, ligne in enumerate(lignes)
                if i not in touchees and ligne[colonne]
            ]
            i = hasard.choice(candidates)
            touchees.add(i)
            if type_erreur == "doublon":
                lignes.append(dict(lignes[i]))
                i = len(lignes) - 1
                touchees.add(i)
            else:
                lignes[i][colonne] = abimer(
                    type_erreur, lignes[i], colonne, hasard
                )
            anomalies.append(
                {
                    "fichier": nom,
                    "ligne": i + 1,
                    "colonne": colonne,
                    "type": type_erreur,
                }
            )
    return anomalies


def ecrire_exports(dossier: Path, seed: int) -> None:
    """Écrire les trois exports fictifs et la liste des erreurs injectées."""
    hasard = random.Random(seed)
    gens = personnes(1000, seed)
    exports = {
        "dons": (COLONNES_DONS, lignes_dons(hasard.sample(gens, 600), hasard)),
        "petition": (
            COLONNES_PETITION,
            lignes_petition(hasard.sample(gens, 400), hasard),
        ),
        "newsletter": (
            COLONNES_NEWSLETTER,
            lignes_newsletter(hasard.sample(gens, 300), hasard),
        ),
    }
    anomalies = []
    for nom, (colonnes, lignes) in exports.items():
        anomalies += injecter_erreurs(nom, lignes, hasard)
        ecrire_csv(dossier / f"{nom}.csv", colonnes, lignes)
    ecrire_csv(
        dossier / "_anomalies.csv",
        ["fichier", "ligne", "colonne", "type"],
        anomalies,
    )
