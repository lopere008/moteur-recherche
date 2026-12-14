import unittest

from index import IndexInverse
from tokenizer import tokenize


class TestTokenize(unittest.TestCase):
    def test_minuscules_et_mots(self):
        self.assertEqual(tokenize("Le CHAT, dort !"), ["le", "chat", "dort"])

    def test_requete_vide(self):
        self.assertEqual(tokenize("???"), [])


class TestIndexInverse(unittest.TestCase):
    def setUp(self):
        self.idx = IndexInverse()
        self.idx.ajouter_document(0, "a.txt", "le chat dort")
        self.idx.ajouter_document(1, "b.txt", "le chien court")

    def test_un_mot(self):
        self.assertEqual(self.idx.chercher("chat"), [0])

    def test_intersection(self):
        self.assertEqual(self.idx.chercher("le"), [0, 1])
        self.assertEqual(self.idx.chercher("chat chien"), [])

    def test_mot_absent(self):
        self.assertEqual(self.idx.chercher("unknown"), [])

    def test_requete_vide(self):
        self.assertEqual(self.idx.chercher("!!!"), [])


if __name__ == "__main__":
    unittest.main()
