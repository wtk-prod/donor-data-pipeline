"""Tester les règles de validité.

Cas choisis par partitions d'équivalence et analyse des valeurs limites
(syllabus ISTQB CTFL v4.0, sections 4.2.1 et 4.2.2).
"""

import pytest

from donorpipe.validite import est_email_valide, telephone_e164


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
