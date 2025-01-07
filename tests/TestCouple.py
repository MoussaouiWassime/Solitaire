import unittest
from Model.Position import *
from Model.Bille import *
from Model.Couple import *
from random import randint

class TestCouple(unittest.TestCase):
    @unittest.skipIf('construireCouple' not in globals(), "construireCouple non écrit")
    def test_construireCouple(self):
        # test itératif
        for _ in range(50):
            li = randint(0, 20)
            co = randint(0, 20)
            for prop in CONST.PROPERTIES:
                b = construireBille(prop)
                p = construirePosition(li, co)
                couple = construireCouple(p, b)
                # Test du type
                self.assertTrue(type_couple(couple), "Le constructeur ne retourne pas le bon type")
                # Test de la position
                self.assertEqual(li, couple[0][0], "La ligne n'est pas correctement affectée dans le couple")
                self.assertEqual(co, couple[0][1], "La colonne n'est pas correctement affectée dans le couple")
                self.assertEqual(prop, couple[1], "La propriété de la bille n'est pas correctement affectée dans le couple")
    @unittest.skipIf('construireCouple' not in globals(), "construireCouple non écrit")
    def test_QUALITE_construireCouple_raise_TypeError(self):
        self.assertRaises(TypeError, construireCouple, "blablabla", construireBille())
        self.assertRaises(TypeError, construireCouple, {CONST.NCOL: "truc", CONST.NLINE: 1}, construireBille())
        self.assertRaises(TypeError, construireCouple, construirePosition(1, 2), "blabla")
        self.assertRaises(TypeError, construireCouple, construirePosition(1, 2), {CONST.PROPERTY: "truc"})

    @unittest.skipIf('getPropertyCouple' not in globals(), "Fonction getPropertyCouple non écrite")
    def test_getPropertyBille(self):
        for prop in CONST.PROPERTIES:
            couple = construireCouple(construirePosition(0, 0), construireBille(prop))
            self.assertEqual(prop, getPropertyCouple(couple), "La fonction ne retourne pas la bonne propriété")

    @unittest.skipIf('getPropertyCouple' not in globals(), "Fonction getPropertyCouple non écrite")
    def test_QUALITE_getPropertyCouple_raise_TypeError(self):
        self.assertRaises(TypeError, getPropertyCouple, "blablabla")
        self.assertRaises(TypeError, getPropertyCouple, ((2, "truc"), CONST.PEG))

    @unittest.skipIf('getBilleCouple' not in globals(), "Fonction getBilleCouple non écrite")
    def test_getBilleCouple(self):
        for prop in CONST.PROPERTIES:
            b = construireBille(prop)
            couple = construireCouple(construirePosition(0, 0), b)
            self.assertEqual(b, getBilleCouple(couple), "La fonction ne retourne pas la bille correspondante")

    @unittest.skipIf('getBilleCouple' not in globals(), "Fonction getBilleCouple non écrite")
    def test_QUALITE_getBilleCouple_raise_TypeError(self):
        self.assertRaises(TypeError, getBilleCouple, "blablabla")
        self.assertRaises(TypeError, getBilleCouple, ((2, "truc"), CONST.PEG))

    @unittest.skipIf('getTuplePositionCouple' not in globals(), "getTuplePositionCouple non écrit")
    def test_getTuplePositionCouple(self):
        # test itératif
        for _ in range(50):
            li = randint(0, 20)
            co = randint(0, 20)
            p = construirePosition(li, co)
            couple = construireCouple(p, construireBille())
            # Test de la position
            self.assertEqual((li, co), getTuplePositionCouple(couple),
                             "La position n'est pas correctement retournée par la fonction")

    @unittest.skipIf('getTuplePositionCouple' not in globals(), "Fonction getTuplePositionCouple non écrite")
    def test_QUALITE_getTuplePositionCouple_raise_TypeError(self):
        self.assertRaises(TypeError, getTuplePositionCouple, "blablabla")
        self.assertRaises(TypeError, getTuplePositionCouple, ((2, "truc"), CONST.PEG))

    @unittest.skipIf('getPositionCouple' not in globals(), "getPositionCouple non écrit")
    def test_getPositionCouple(self):
        # test itératif
        for _ in range(50):
            li = randint(0, 20)
            co = randint(0, 20)
            p = construirePosition(li, co)
            couple = construireCouple(p, construireBille())
            # Test de la position
            self.assertEqual(p, getPositionCouple(couple),
                             "La position n'est pas correctement retournée par la fonction")

    @unittest.skipIf('getPositionCouple' not in globals(), "Fonction getPositionCouple non écrite")
    def test_QUALITE_getPositionCouple_raise_TypeError(self):
        self.assertRaises(TypeError, getPositionCouple, "blablabla")
        self.assertRaises(TypeError, getPositionCouple, ((2, "truc"), CONST.PEG))

