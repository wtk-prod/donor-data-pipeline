"""Tester le générateur de données fictives."""

import csv
import random

from donorpipe.fictif import (
    COLONNES_DONS,
    COLONNES_NEWSLETTER,
    COLONNES_PETITION,
    DATE_REFERENCE,
    ecrire_exports,
    lignes_dons,
    lire_codes_postaux,
    personnes,
)
from donorpipe.validite import (
    age,
    date_naissance,
    est_email_valide,
    est_numero_rn_valide,
    telephone_e164,
)

DOMAINES_RESERVES = ("@example.com", "@example.net", "@example.org")


def test_codes_postaux_de_wallonie_et_de_bruxelles():
    adresses = lire_codes_postaux()
    assert len(adresses) == 1592
    assert ("1000", "Bruxelles") in adresses
    assert ("5000", "Namur") in adresses
    assert ("9000", "Gent") not in adresses


def test_meme_seed_memes_personnes():
    assert personnes(50, seed=7) == personnes(50, seed=7)


def test_autre_seed_autres_personnes():
    assert personnes(50, seed=7) != personnes(50, seed=8)


def test_personnes_valides_selon_le_chapitre_2():
    adresses = set(lire_codes_postaux())
    for p in personnes(500, seed=1):
        assert est_email_valide(p.email)
        assert p.email.endswith(DOMAINES_RESERVES)
        assert telephone_e164("0" + p.mobile) is not None
        assert 18 <= age(p.naissance, DATE_REFERENCE) <= 90
        assert est_numero_rn_valide(p.numero_rn)
        if p.genre != "X":
            ordre_impair = int(p.numero_rn[6:9]) % 2 == 1
            assert ordre_impair == (p.genre == "M")
        assert (p.code_postal, p.localite) in adresses


FORMULAIRE = "Don en ligne (rGive)"


def test_colonnes_des_dons_selon_le_releve(releve):
    champs = [champ for champ, _ in releve[FORMULAIRE]]
    assert COLONNES_DONS == ["type_don", "montant", *champs]


def test_dons_au_format_du_formulaire(releve):
    obligatoires = [champ for champ, oui in releve[FORMULAIRE] if oui]
    dons = lignes_dons(personnes(200, seed=3), random.Random(3))

    for ligne in dons:
        for champ in obligatoires:
            assert ligne[champ], f"Champ obligatoire vide : {champ}"

        assert ligne["civility"] in {"Mme", "M", "X"}
        assert ligne["montant"] >= 1

        if ligne["phone"]:
            assert telephone_e164(ligne["phone"]) is not None
        if ligne["birthdate"]:
            assert date_naissance(ligne["birthdate"]) is not None


def test_colonnes_petition_et_newsletter_selon_le_releve(releve):
    petition = [champ for champ, _ in releve["Pétition (SPIP)"]]
    newsletter = [champ for champ, _ in releve["Newsletter (SPIP)"]]
    assert COLONNES_PETITION == petition
    assert COLONNES_NEWSLETTER == newsletter


def lire(chemin):
    with open(chemin, encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier))


def test_meme_seed_memes_fichiers(tmp_path):
    ecrire_exports(tmp_path / "a", seed=42)
    ecrire_exports(tmp_path / "b", seed=42)
    for nom in ["dons", "petition", "newsletter", "_anomalies"]:
        fichier_a = (tmp_path / "a" / f"{nom}.csv").read_bytes()
        assert fichier_a == (tmp_path / "b" / f"{nom}.csv").read_bytes()


def test_nombre_de_lignes(tmp_path):
    ecrire_exports(tmp_path, seed=42)
    assert len(lire(tmp_path / "dons.csv")) == 600
    assert len(lire(tmp_path / "petition.csv")) == 408
    assert len(lire(tmp_path / "newsletter.csv")) == 306


def test_chaque_erreur_injectee_est_bien_une_erreur(tmp_path):
    ecrire_exports(tmp_path, seed=42)
    anomalies = lire(tmp_path / "_anomalies.csv")
    lieux = {(a["fichier"], a["ligne"]) for a in anomalies}
    assert len(lieux) == len(anomalies)
    for a in anomalies:
        lignes = lire(tmp_path / f"{a['fichier']}.csv")
        ligne = lignes[int(a["ligne"]) - 1]
        valeur = ligne[a["colonne"]]
        if a["type"] == "obligatoire vide":
            assert valeur == ""
        elif a["type"] == "e-mail invalide":
            assert not est_email_valide(valeur)
        elif a["type"] == "téléphone invalide":
            assert telephone_e164(valeur) is None
        elif a["type"] == "date invalide":
            assert date_naissance(valeur) is None
        elif a["type"] == "numéro RN invalide":
            assert not est_numero_rn_valide(valeur)
        elif a["type"] == "doublon":
            assert ligne in lignes[: int(a["ligne"]) - 1]
