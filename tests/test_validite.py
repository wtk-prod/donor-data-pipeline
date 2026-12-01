"""Tester les règles de validité.

Cas choisis par partitions d'équivalence (syllabus ISTQB CTFL v4.0,
section 4.2.1).
"""

import pytest

from donorpipe.validite import est_email_valide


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
