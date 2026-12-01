"""Règles de validité des champs des formulaires.

Chaque fonction lit une valeur sans la modifier : elle renvoie un verdict,
ou la valeur lue, ou None si la valeur est invalide.
"""

import re

import phonenumbers

# Expression de la spécification HTML (WHATWG), « valid email address ».
EMAIL = re.compile(
    r"^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9]"
    r"(?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
    r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$"
)


def est_email_valide(valeur: str | None) -> bool:
    """Dire si la valeur est une adresse valide selon la spécification HTML."""
    return valeur is not None and EMAIL.fullmatch(valeur) is not None


def telephone_e164(valeur: str | None) -> str | None:
    """Renvoyer le numéro au format international E.164, ou None.

    Un numéro sans indicatif est lu comme un numéro belge.
    """
    if not valeur:
        return None
    try:
        numero = phonenumbers.parse(valeur, "BE")
    except phonenumbers.NumberParseException:
        return None
    if not phonenumbers.is_valid_number(numero):
        return None
    return phonenumbers.format_number(
        numero, phonenumbers.PhoneNumberFormat.E164
    )
