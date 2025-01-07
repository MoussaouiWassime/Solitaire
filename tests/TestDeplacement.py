import unittest


from Model.Position import *
from Model.Deplacement import *
from Model.Bille import *
from Model.Couple import *
from random import randint, choice


class TestDeplacement(unittest.TestCase):
    @unittest.skipIf('construireDeplacement' not in globals(), "Constructeur non écrit")
    def test_construireDeplacement(self):
        lst = list(CONST.PROPERTIES)
        for _ in range(10):
            s_li = randint(0, 20)
            s_co = randint(0, 20)
            s_p = CONST.EMPTY
            while s_p == CONST.EMPTY:
                s_p = choice(lst)
            src = ((s_li, s_co), s_p)
            d_li = randint(0, 20)
            d_co = randint(0, 20)
            dst = d_li, d_co
            n = randint(1, 5)
            rm_lst = []
            while n > 0:
                p = choice(lst)
                while p == CONST.EMPTY:
                    p = choice(lst)
                rm_lst.append(((randint(0, 20), randint(0,20)), p))
                n -= 1
            dep = construireDeplacement(src, tupleToPosition(dst), rm_lst)
            self.assertTrue(type_deplacement(dep), "Le constructeur ne retourne pas un déplacement")
            self.assertEqual(((s_li, s_co), s_p), dep[CONST.SRC], "Le couple de la bille à déplacer n'est pas correct")
            self.assertEqual((d_li, d_co), dep[CONST.DST], "La position de destination n'est pas correcte")
            for i in range(len(rm_lst)):
                self.assertEqual(rm_lst[i], dep[CONST.RM_LST][i], f"Le {i+1}ième couple de bille à supprimer n'est pas correct")

    @unittest.skipIf('construireDeplacement' not in globals(), "Constructeur non écrit")
    def test_QUALITE_construireDeplacement_raise_TypeError(self):
        # Test du premier paramètre
        self.assertRaises(TypeError, construireDeplacement, "blablabla", construirePosition(0, 0),
                         [((0, 0), CONST.PEG)])
        self.assertRaises(TypeError, construireDeplacement, {CONST.NLINE: 1, "truc": 2}, construirePosition(0, 0),
                          [((0, 0), CONST.PEG)])
        # Test du second paramètre
        self.assertRaises(TypeError, construireDeplacement, ((1, 1), CONST.PEG), "blablabla",
                          [((0, 0), CONST.PEG)])
        self.assertRaises(TypeError, construireDeplacement, ((1, 1), CONST.PEG), {CONST.NLINE: 1, "truc": 2},
                          [((1, 1), CONST.PEG)])
        # Test du troisième paramètre
        self.assertRaises(TypeError, construireDeplacement, ((1, 1), CONST.PEG),
                          construirePosition(1, 1), "blablabla")
        self.assertRaises(TypeError, construireDeplacement, ((1, 1), CONST.PEG),
                          construirePosition(1, 1), [{CONST.NLINE: 1, "truc": 2}])
        self.assertRaises(TypeError, construireDeplacement, ((1, 1), CONST.PEG),
                          construirePosition(1, 1), [((1, 1), CONST.PEG), ((2, 2), "truc")])

    @unittest.skipIf('getSourcePositionDeplacement' not in globals(), "Fonction getSourcePositionDeplacement non écrite")
    def test_getSourcePositionDeplacement(self):
        for _ in range(10):
            s_li = randint(0, 20)
            s_co = randint(0, 20)
            dep = construireDeplacement(((s_li, s_co), CONST.PEG), construirePosition(0, 0), [((0, 0), CONST.PEG)])
            self.assertEqual(construirePosition(s_li, s_co), getSourcePositionDeplacement(dep),
                             "getSourcePositionDeplacement ne retourne pas la bonne position")

    @unittest.skipIf('getSourcePositionDeplacement' not in globals(), "Fonction getSourcePositionDeplacement non écrite")
    def test_QUALITE_getSourceDeplacement_raise_TypeError(self):
        self.assertRaises(TypeError, getSourcePositionDeplacement, "blablabla")
        self.assertRaises(TypeError, getSourcePositionDeplacement, {CONST.SRC: 5, CONST.DST: None, CONST.RM_LST: 8})

    @unittest.skipIf('getDestinationPositionDeplacement' not in globals(), "Fonction getDestinationPositionDeplacement non écrite")
    def test_getDestinationPositionDeplacement(self):
        for _ in range(10):
            li = randint(0, 20)
            co = randint(0, 20)
            pos = construirePosition(li, co)
            dep = construireDeplacement(((0, 0), CONST.PEG), pos, [((0, 0), CONST.PEG)])
            self.assertEqual(pos, getDestinationPositionDeplacement(dep),
                             "getDestinationPositionDeplacement ne retourne pas la bonne position")

    @unittest.skipIf('getDestinationPositionDeplacement' not in globals(), "Fonction getDestinationPositionDeplacement non écrite")
    def test_QUALITE_getDestinationDeplacement_raise_TypeError(self):
        self.assertRaises(TypeError, getDestinationPositionDeplacement, "blablabla")
        self.assertRaises(TypeError, getDestinationPositionDeplacement, {CONST.SRC: 5, CONST.DST: None, CONST.RM_LST: 8})

