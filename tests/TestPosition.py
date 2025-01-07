import unittest

from Model.Position import *
from random import randint


class TestPosition(unittest.TestCase):
    @unittest.skipIf('construirePosition' not in globals(), "Constructeur non écrit")
    def test_construirePosition(self):
        # test itératif
        for _ in range(50):
            li = randint(0, 10)
            co = randint(0, 10)
            position = construirePosition(li, co)
            self.assertTrue(type(position), "L'objet retourné par le constructeur ne correspond pas à une position")
            self.assertEqual(li, position[CONST.NLINE], "La ligne ne correspond pas " + "Confusion ligne/colonne ?" if li == position[CONST.NCOL] else "")
            self.assertEqual(co, position[CONST.NCOL], "La colonne ne correspond pas " + "Confusion ligne/colonne ?" if co == position[CONST.NLINE] else "")

    @unittest.skipIf('construirePosition' not in globals(), "Constructeur non écrit")
    def test_QUALITY_construirePosition_raise_TypeError(self):
        self.assertRaises(TypeError, construirePosition, "nothing", 10)
        self.assertRaises(TypeError, construirePosition, 10, "nothing")

    @unittest.skipIf('getLignePosition' not in globals(), "Fonction getLignePosition non écrite")
    def test_getLignePosition(self):
        # test itératif
        for _ in range(50):
            li = randint(0, 10)
            co = randint(0, 10)
            position = construirePosition(li, co)
            self.assertEqual(li, getLignePosition(position), "La ligne ne correspond pas " + "Confusion ligne/colonne ?"
                if li == position[CONST.NCOL] or li == position[CONST.NLINE] else "")

    @unittest.skipIf('getLignePosition' not in globals(), "Fonction getLignePosition non écrite")
    def test_QUALITY_getLignePosition_raise_TypeError(self):
        self.assertRaises(TypeError, getLignePosition, "blablabla")
        self.assertRaises(TypeError, getLignePosition, { CONST.NLINE: 5, CONST.BOARD: None})
        self.assertRaises(TypeError, getLignePosition, { CONST.NCOL: 5, CONST.BOARD: None})

    @unittest.skipIf('getColonnePosition' not in globals(), "Fonction getColonnePosition non écrite")
    def test_getColonnePosition(self):
        # test itératif
        for _ in range(50):
            li = randint(0, 10)
            co = randint(0, 10)
            position = construirePosition(li, co)
            self.assertEqual(co, getColonnePosition(position), "La ligne ne correspond pas " + "Confusion ligne/colonne ?"
                if co == position[CONST.NCOL] or co == position[CONST.NLINE] else "")

    @unittest.skipIf('getColonnePosition' not in globals(), "Fonction getColonnePosition non écrite")
    def test_QUALITY_getColonnePosition_raise_TypeError(self):
        self.assertRaises(TypeError, getLignePosition, "blablabla")
        self.assertRaises(TypeError, getLignePosition, { CONST.NLINE: 5, CONST.BOARD: None})
        self.assertRaises(TypeError, getLignePosition, { CONST.NCOL: 5, CONST.BOARD: None})

    @unittest.skipIf('tupleToPosition' not in globals(), "Fonction tupleToPosition non écrite")
    def test_tupleToPosition(self):
        for _ in range(10):
            li = randint(0, 20)
            co = randint(0, 20)
            pos = tupleToPosition((li, co))
            self.assertTrue(type_position(pos), "La fonction ne retourne pas une position")
            self.assertEqual(li, pos[CONST.NLINE], "La ligne est mal enregistrée")
            self.assertEqual(co, pos[CONST.NCOL], "La colonne est mal enregistrée")

    @unittest.skipIf('tupleToPosition' not in globals(), "Fonction tupleToPosition non écrite")
    def test_QUALITY_tupleToPosition_raise_TypeError(self):
        self.assertRaises(TypeError, tupleToPosition, "blablabla")
        self.assertRaises(TypeError, tupleToPosition, (10, "blablabla"))
        self.assertRaises(TypeError, tupleToPosition, ("blablabla", 10))

    @unittest.skipIf('positionToTuple' not in globals(), "Fonction positionToTuple non écrite")
    def test_positionToTuple(self):
        for _ in range(10):
            li = randint(0, 20)
            co = randint(0, 20)
            pos = {CONST.NLINE: li, CONST.NCOL: co}
            t = positionToTuple(pos)
            self.assertTrue(type_tuple_position(t), "La fonction ne retourne pas un tuple de position")
            self.assertEqual(li, t[0], "La ligne est mal retournée")
            self.assertEqual(co, t[1], "La colonne est mal retournée")

    @unittest.skipIf('positionToTuple' not in globals(), "Fonction positionToTuple non écrite")
    def test_QUALITY_positionToTuple_raise_TypeError(self):
        self.assertRaises(TypeError, tupleToPosition, "blablabla")
        self.assertRaises(TypeError, tupleToPosition, {CONST.NLINE: 2})
        self.assertRaises(TypeError, tupleToPosition, {CONST.NLINE: 2, CONST.NCOL: "truc"})
