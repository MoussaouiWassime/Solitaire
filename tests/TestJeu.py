# tests/TestJeu.py
import unittest

from Model.Jeu import *


class TestJeu(unittest.TestCase):
    def setUp(self):
        self.centers = {
            CONST.ENGLISH: {CONST.NLINE: 3, CONST.NCOL: 3},
            CONST.DIAMOND: {CONST.NLINE: 4, CONST.NCOL: 4},
            CONST.EUROPE: {CONST.NLINE: 2, CONST.NCOL: 3},
            CONST.GERMAN: {CONST.NLINE: 4, CONST.NCOL: 4},
            CONST.ASYMMETRIC: {CONST.NLINE: 4, CONST.NCOL: 3},
        }

    @unittest.skipIf("construireJeu" not in globals(), "Fonction construireJeu non écrite")
    def test_construireJeu(self):
        for config in CONST.CONFIGURATIONS:
            jeu = construireJeu(config)
            self.assertTrue(type_jeu(jeu), "La fonction construireJeu ne retourne pas le bon 'type'")
            self.assertEqual(config, jeu[CONST.NAME], "Le nom du jeu n'est pas correct")
            self.assertEqual(self.centers[config], jeu[CONST.CENTER], "La position de la bille à retirer n'est pas correcte")
            self.assertEqual(CONST.ALL if config != CONST.ASYMMETRIC else CONST.NONE,
                             jeu[CONST.SYMMETRIES], "La valeur des symétries n'est pas correcte")

    @unittest.skipIf("construireJeu" not in globals(), "Fonction construireJeu non écrite")
    def test_QUALITE_construireJeu_raise_TypeError(self):
        self.assertRaises(TypeError, construireJeu, 45)
        self.assertRaises(TypeError, construireJeu, {CONST.NLINE: 12})

    @unittest.skipIf("construireJeu" not in globals(), "Fonction construireJeu non écrite")
    def test_QUALITE_construireJeu_raise_ValueError(self):
        self.assertRaises(ValueError, construireJeu, "blablabla")
        self.assertRaises(ValueError, construireJeu, CONST.NONE)

    @unittest.skipIf("getPlateauJeu" not in globals(), "Fonction getPlateauJeu non écrite")
    def test_getPlateauJeu(self):
        jeu = construireJeu(CONST.ENGLISH)
        self.assertTrue(type_plateau(getPlateauJeu(jeu)))

    @unittest.skipIf("getPlateauJeu" not in globals(), "getPlateauJeu non écrite")
    def test_QUALITE_getPlateauJeu_raise_TypeError(self):
        self.assertRaises(TypeError, getPlateauJeu, "blablabla")
        self.assertRaises(TypeError, getPlateauJeu, {CONST.NLINE: 12})

    @unittest.skipIf("getCentreJeu" not in globals(), "getCentreJeu non écrite")
    def test_getCentreJeu(self):
        for config in CONST.CONFIGURATIONS:
            jeu = construireJeu(config)
            self.assertEqual(self.centers[config], getCentreJeu(jeu))

    @unittest.skipIf("getCentreJeu" not in globals(), "getCentreJeu non écrite")
    def test_QUALITE_getCentreJeu_raise_TypeError(self):
        self.assertRaises(TypeError, getCentreJeu, "blablabla")
        self.assertRaises(TypeError, getCentreJeu, {CONST.NLINE: 12})

    @unittest.skipIf("getNomJeu" not in globals(), "getNomJeu non écrites")
    def test_getNomJeu(self):
        for config in CONST.CONFIGURATIONS:
            jeu = construireJeu(config)
            self.assertEqual(config, getNomJeu(jeu))

    @unittest.skipIf("getNomJeu" not in globals(), "getNomJeu non écrite")
    def test_QUALITE_getNomJeu_raise_TypeError(self):
        self.assertRaises(TypeError, getNomJeu, "blablabla")
        self.assertRaises(TypeError, getNomJeu, {CONST.NLINE: 12})

    @unittest.skipIf("getSymetriesJeu" not in globals(), "getSymetriesJeu non écrite")
    def test_getSymetriesJeu(self):
        for config in CONST.CONFIGURATIONS:
            jeu = construireJeu(config)
            symetrie = CONST.NONE if config == CONST.ASYMMETRIC else CONST.ALL
            self.assertEqual(symetrie, getSymetriesJeu(jeu))

    @unittest.skipIf("getSymetriesJeu" not in globals(), "getSymetriesJeu non écrite")
    def test_QUALITE_getSymetriesJeu_raise_TypeError(self):
        self.assertRaises(TypeError, getSymetriesJeu, "blablabla")
        self.assertRaises(TypeError, getSymetriesJeu, {CONST.NLINE: 12})
