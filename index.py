from collections import defaultdict
from tokenizer import tokenize 
class IndexInverse:
    def __init__(self):
        # mot -> ensemble des ids de documents qui le contiennent
        self.index = defaultdict(set)
        # id -> nom du fichier (pour afficher les résultats)
        self.documents = {}

    def ajouter_document(self, doc_id: int, nom: str, texte: str):
        self.documents[doc_id] = nom 
        for mot in tokenize(texte):
            self.index[mot].add(doc_id)
    def chercher(self, requete: str) ->list[int]:
        mots = tokenize(requete)
        if not mots:
            return []
        resultat = self.index.get(mots[0], set()).copy()
        for mot in mots[1:]:
            resultat &= self.index.get(mot, set())
        return sorted(resultat)