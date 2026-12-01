"""Règles de validité des champs des formulaires.

Chaque fonction lit une valeur sans la modifier : elle renvoie un verdict,
ou la valeur lue, ou None si la valeur est invalide.
"""

import re
from datetime import date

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


DATE_JJ_MM_AAAA = re.compile(r"\d{2}/\d{2}/\d{4}", re.ASCII)
AGE_MAXIMUM = 120  # choix du projet


def date_naissance(valeur: str | None) -> date | None:
    """Lire une date au format du formulaire de don, jj/mm/aaaa, ou None."""
    if valeur is None or not DATE_JJ_MM_AAAA.fullmatch(valeur):
        return None
    try:
        return date.strptime(valeur, "%d/%m/%Y")
    except ValueError:
        return None


def age(naissance: date, aujourd_hui: date) -> int:
    """Renvoyer l'âge en années complètes."""
    annees = aujourd_hui.year - naissance.year
    if (aujourd_hui.month, aujourd_hui.day) < (naissance.month, naissance.day):
        annees -= 1  # anniversaire pas encore passé cette année
    return annees


def est_naissance_plausible(naissance: date, aujourd_hui: date) -> bool:
    """Dire si l'âge est compris entre 0 et AGE_MAXIMUM ans."""
    return 0 <= age(naissance, aujourd_hui) <= AGE_MAXIMUM
