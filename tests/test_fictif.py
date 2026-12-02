"""Tester le générateur de données fictives."""

from donorpipe.fictif import DATE_REFERENCE, lire_codes_postaux, personnes
from donorpipe.validite import (
    age,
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
