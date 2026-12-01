"""Tester les règles de validité.

Cas choisis par partitions d'équivalence et analyse des valeurs limites
(syllabus ISTQB CTFL v4.0, sections 4.2.1 et 4.2.2).
"""

from datetime import date

import pytest

from donorpipe.validite import (
    chiffres_numero_rn,
    cle_numero_rn,
    date_naissance,
    est_email_valide,
    est_naissance_plausible,
    est_numero_rn_valide,
    telephone_e164,
)

AUJOURD_HUI = date(2026, 11, 30)


@pytest.mark.parametrize(
    "valeur, attendu",
    [
        ("jean.dupont@exemple.test", True),
        ("JEAN@LOCALHOST", True),
        ("jean dupont@exemple.test", False),
        ("@exemple.test", False),
        ("jean.dupont@", False),
        ("jean@exemple.test\n", False),
        ("", False),
        (None, False),
    ],
)
def test_email(valeur, attendu):
    assert est_email_valide(valeur) is attendu


@pytest.mark.parametrize(
    "valeur, attendu",
    [
        ("012 34 56 78", "+3212345678"),
        ("0450 00 12 34", "+32450001234"),
        ("+32 450 00 12 34", "+32450001234"),
        ("0032 450 00 12 34", "+32450001234"),
        ("+33 6 12 34 56 78", "+33612345678"),
        ("0450 00 12 3", None),
        ("0450 00 12 345", None),
        ("pas un numéro", None),
        ("", None),
        (None, None),
    ],
)
def test_telephone(valeur, attendu):
    assert telephone_e164(valeur) == attendu


@pytest.mark.parametrize(
    "valeur, attendu",
    [
        ("12/03/1985", date(1985, 3, 12)),
        ("1/3/1985", None),
        (" 12/03/1985", None),
        ("1985-03-12", None),
        ("", None),
        (None, None),
        ("28/02/2023", date(2023, 2, 28)),
        ("29/02/2023", None),
        ("29/02/2024", date(2024, 2, 29)),
        ("30/02/2024", None),
        ("30/04/1985", date(1985, 4, 30)),
        ("31/04/1985", None),
    ],
)
def test_date_au_format_du_formulaire(valeur, attendu):
    assert date_naissance(valeur) == attendu


@pytest.mark.parametrize(
    "naissance, attendu",
    [
        (date(1985, 3, 12), True),
        (date(1885, 3, 12), False),
        (date(2030, 1, 1), False),
    ],
)
def test_naissance_plausible(naissance, attendu):
    assert est_naissance_plausible(naissance, AUJOURD_HUI) is attendu


@pytest.mark.parametrize(
    "naissance, attendu",
    [
        (date(2026, 11, 30), True),
        (date(2026, 12, 1), False),
        (date(1905, 12, 1), True),
        (date(1905, 11, 30), False),
    ],
)
def test_naissance_plausible_aux_limites(naissance, attendu):
    assert est_naissance_plausible(naissance, AUJOURD_HUI) is attendu


@pytest.mark.parametrize(
    "base, ne_apres_1999, attendu",
    [
        ("420122051", False, "81"),
        ("850730033", False, "28"),
        ("050312124", True, "59"),
    ],
)
def test_cle_selon_le_registre_national(base, ne_apres_1999, attendu):
    assert cle_numero_rn(base, ne_apres_1999) == attendu


@pytest.mark.parametrize(
    "valeur, attendu",
    [
        ("8507300332", None),
        ("85073003328", "85073003328"),
        ("850730033280", None),
        ("42.01.22.051-81", "42012205181"),
        ("85073003328x", None),
    ],
)
def test_chiffres_du_numero(valeur, attendu):
    assert chiffres_numero_rn(valeur) == attendu


@pytest.mark.parametrize(
    "valeur, attendu",
    [
        ("42.01.22.051-81", True),
        ("05031212459", True),
        ("85073003327", False),
        ("", False),
        (None, False),
    ],
)
def test_numero_rn(valeur, attendu):
    assert est_numero_rn_valide(valeur) is attendu
