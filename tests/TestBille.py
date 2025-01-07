import unittest
from Model.Position import *
from Model.Consts import CONST
from Model.Bille import *
from random import randint


class TestBille(unittest.TestCase):
    @unittest.skipIf('construireBille' not in globals(), "construireBille non écrit")
    def test_construireBille(self):
        # test itératif
        for _ in range(50):
            for prop in CONST.PROPERTIES:
                p = construireBille(prop)
                # Test du type
                self.assertTrue(type_bille(p), "Le constructeur ne retourne pas le bon type")
                # Test de la position
                self.assertEqual(prop, p[CONST.PROPERTY], "La propriété n'est pas bien affectée")
        p = construireBille()
        self.assertEqual(CONST.PEG, p[CONST.PROPERTY],
                         "Par défaut, le constructeur doit retourner une bille normale (const.PEG)")

    @unittest.skipIf('construireBille' not in globals(), "construireBille non écrit")
    def test_QUALITE_construireBille_raise_TypeError(self):
        self.assertRaises(TypeError, construireBille, 10)
        self.assertRaises(TypeError, construireBille, {CONST.NLINE: 5})

    @unittest.skipIf('construireBille' not in globals(), "construireBille non écrit")
    def test_QUALITE_construireBille_raise_ValueError(self):
        self.assertRaises(ValueError, construireBille, "blablabla")

    @unittest.skipIf('construireVide' not in globals(), "construireVide non écrit")
    def test_construireVide(self):
        b = construireVide()
        self.assertTrue(type_bille(b), "Le constructeur ne retourne pas un type 'Bille'")
        self.assertEqual(CONST.EMPTY, b[CONST.PROPERTY], "Le constructeur ne retourne pas un vide (const.EMPTY)")

    @unittest.skipIf('getPropertyBille' not in globals(), "Fonction getPropertyBille non écrite")
    def test_getPropertyBille(self):
        for prop in CONST.PROPERTIES:
            p = construireBille(prop)
            self.assertEqual(prop, getPropertyBille(p), "La méthode ne retourne pas la bonne propriété")

    @unittest.skipIf('getPropertyBille' not in globals(), "Fonction getPropertyBille non écrite")
    def test_QUALITY_getPropertyBille_raise_TypeError(self):
        self.assertRaises(TypeError, getPropertyBille, "blablabla")
        self.assertRaises(TypeError, getPropertyBille, {CONST.NCOL: (5, 2)})

    @unittest.skipIf('setPropertyBille' not in globals(), "Fonction setPropertyBille non écrite")
    def test_setPropertyBille(self):
        p = construireBille(CONST.PEG)
        for prop in CONST.PROPERTIES:
            setPropertyBille(p, prop)
            self.assertEqual(prop, p[CONST.PROPERTY], "La fonction ne modifie pas la propriété de la bille")

    @unittest.skipIf('setPropertyBille' not in globals(), "Fonction setPropertyBille non écrite")
    def test_QUALITY_setPropertyBille_raise_TypeError(self):
        self.assertRaises(TypeError, setPropertyBille, "blablabla", CONST.PEG)
        self.assertRaises(TypeError, setPropertyBille, {CONST.NCOL: (5, 2)}, CONST.PEG)
        peg = {CONST.PROPERTY: CONST.EMPTY}
        self.assertRaises(TypeError, setPropertyBille, peg, 10)
        self.assertRaises(TypeError, setPropertyBille, peg, {CONST.NLINE: 10})

    @unittest.skipIf('setPropertyBille' not in globals(), "Fonction setPropertyBille non écrite")
    def test_QUALITY_setPropertyBille_raise_ValueError(self):
        p = {CONST.PROPERTY: CONST.EMPTY}
        self.assertRaises(ValueError, setPropertyBille, p, "blablabla")

