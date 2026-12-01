"""Règles de validité des champs des formulaires.

Chaque fonction lit une valeur sans la modifier et renvoie un verdict.
"""

import re

# Expression de la spécification HTML (WHATWG), « valid email address ».
EMAIL = re.compile(
    r"^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9]"
    r"(?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
    r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$"
)


def est_email_valide(valeur: str | None) -> bool:
    """Dire si la valeur est une adresse valide selon la spécification HTML."""
    return valeur is not None and EMAIL.fullmatch(valeur) is not None
