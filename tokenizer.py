import re


def tokenize(texte: str) -> list[str]:
    """Transforme un texte en liste de mots (tokens) en minuscule."""
    texte = texte.lower()
    return re.findall(r"\w+", texte)
