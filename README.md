# Moteur de recherche

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

Petit moteur de recherche en Python réalisé pour explorer les notions vues dans *Grokking Algorithms* (index inverse, intersection d'ensembles, tokenisation). L'objectif est de partir d'un corpus de fichiers texte, de construire un index en mémoire, puis d'interroger cet index depuis un shell interactif.

## Fonctionnement

- `tokenizer.py` — met le texte en minuscules et le découpe en tokens (`\w+`).
- `index.py` — `IndexInverse` associe chaque mot à l'ensemble des identifiants de documents qui le contiennent. Une recherche sur plusieurs mots retourne l'intersection des documents correspondants.
- `main.py` — charge les fichiers `*.txt` du dossier `corpus`, construit l'index et lance une boucle de recherche interactive. Une ligne vide quitte le programme.

## Utilisation

```bash
python3 main.py
```

Exemple :

```
Recherche > index inverse
 - 01-index-inverse.txt
 - 02-tokenisation.txt
```

Le dossier `corpus/` contient quelques fichiers d'exemple. Ajoutez vos propres fichiers `.txt` pour les indexer.

## Tests

Les tests utilisent uniquement la bibliothèque standard (`unittest`) :

```bash
python3 -m unittest discover -s tests -v
```

## Avancement

- [x] Tokenisation (minuscules, extraction des mots)
- [x] Index inverse en mémoire
- [x] Recherche à plusieurs mots par intersection
- [x] Interface en ligne de commande
- [x] Corpus d'exemple et tests unitaires
- [ ] Persistence de l'index sur disque
- [ ] Pertinence classée (fréquence des termes / TF-IDF)
- [ ] Recherche avec opérateurs OU et négation
- [ ] Interface web

Projet encore expérimental : l'index est reconstruit à chaque lancement et les résultats sont triés par identifiant de document, sans classement par pertinence.
