from pathlib import Path
from index import IndexInverse

idx = IndexInverse()
for i, fichier in enumerate(sorted(Path("corpus").glob("*.txt"))):
    idx.ajouter_document(i, fichier.name, fichier.read_text(encoding="utf-8"))

while True:
    q = input("Recherche > ")
    if not q:
        break
    for doc_id in idx.chercher(q):
        print(" -", idx.documents[doc_id])