"""
Sécurité / validation des entrées.

Contexte important : cette application est une app de BUREAU (Tkinter),
pas une app web. Il n'y a donc pas de navigateur qui interprète du HTML/JS
issu de la base de données : le concept classique de "XSS" (injection de
script exécuté par un navigateur) ne s'applique pas ici, il n'y a aucun
moteur de rendu HTML dans le programme.

Ce qui s'applique réellement, et que ce module traite :

1. Injection SQL : déjà neutralisée dans db.py, qui utilise exclusivement
   des requêtes paramétrées (`?`), jamais de concaténation de chaînes dans
   le SQL. Aucune donnée utilisateur n'est jamais insérée directement dans
   une requête.
2. Caractères de contrôle / séquences d'échappement malformées : un texte
   collé depuis une source externe peut contenir des caractères invisibles
   ou des séquences de contrôle qui perturbent l'affichage ou l'export.
   -> nettoyés ici.
3. Entrées surdimensionnées : un texte extrêmement long pourrait dégrader
   l'interface ou gonfler la base de données inutilement.
   -> tronqué ici à des limites raisonnables.
4. Fichiers de préférences corrompus/modifiés à la main (settings.json) :
   des types de données invalides pourraient faire planter l'application.
   -> validés ici avant utilisation.
"""

import re

MAX_DECK_NAME_LEN = 60
MAX_DECK_DESC_LEN = 300
MAX_CARD_TEXT_LEN = 800

# Caractères de contrôle non imprimables (hors saut de ligne \n et tabulation \t)
_CONTROL_CHARS_RE = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]')
# Espaces multiples consécutifs (hors sauts de ligne) à réduire à un seul
_MULTI_SPACE_RE = re.compile(r'[ \t]{3,}')


def sanitize_text(value, max_length: int = None) -> str:
    """Nettoie une chaîne saisie par l'utilisateur avant stockage/affichage :
    retire les caractères de contrôle, réduit les espaces excessifs,
    coupe les bords, et tronque à une longueur maximale raisonnable."""
    if value is None:
        return ''
    value = str(value)
    value = _CONTROL_CHARS_RE.sub('', value)
    value = _MULTI_SPACE_RE.sub('  ', value)
    value = value.strip()
    if max_length is not None and len(value) > max_length:
        value = value[:max_length].rstrip()
    return value


def sanitize_deck_name(value: str) -> str:
    return sanitize_text(value, MAX_DECK_NAME_LEN)


def sanitize_deck_description(value: str) -> str:
    return sanitize_text(value, MAX_DECK_DESC_LEN)


def sanitize_card_text(value: str) -> str:
    return sanitize_text(value, MAX_CARD_TEXT_LEN)


def sanitize_icon(value: str, allowed_icons) -> str:
    """Un champ icône doit rester un petit token connu ; retombe sur un
    défaut sûr si la valeur ne fait pas partie de la liste attendue."""
    if value in allowed_icons:
        return value
    return allowed_icons[0] if allowed_icons else '📚'


_HEX_COLOR_RE = re.compile(r'^#[0-9A-Fa-f]{6}$')


def sanitize_color(value: str, default: str = '#6366F1') -> str:
    """N'accepte qu'un format de couleur hexadécimale strict (#RRGGBB),
    évitant toute valeur inattendue transmise à ttk/Tk."""
    if isinstance(value, str) and _HEX_COLOR_RE.match(value):
        return value
    return default
