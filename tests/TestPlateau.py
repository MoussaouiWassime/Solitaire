import unittest
from Model.Plateau import *



class TestPlateau(unittest.TestCase):
    @unittest.skipIf('construirePlateauAnglais' not in globals(), "Constructeur non écrit (config. ENGLISH)")
    def test_construirePlateauAnglais(self):
        p = construirePlateauAnglais()
        self.assertTrue(type_plateau(p))
        cases = set([(li, co) for li in range(2, 5) for co in range(0, 7)]) | set([(li, co) for li in range(0, 7) for co in range(2, 5)])
        vide = 3, 3
        # vérification détaillée
        self.assertEqual(7, len(p), "Le plateau devrait avoir 7 lignes")
        for li in range(7):
            self.assertEqual(7, len(p[li]), f"La {li+1}ème ligne devrait avoir 7 cases")
            for co in range(7):
                c = (li, co)
                if c in cases:
                    if c == vide:
                        self.assertEqual(CONST.EMPTY, p[li][co][CONST.PROPERTY], f"La case de coordonnées {c} devrait être vide (CONST.EMPTY)")
                    else:
                        self.assertEqual(CONST.PEG, p[li][co][CONST.PROPERTY], f"La case de coordonnées {c} devrait contenir une bille (CONST.PEG)")
                else:
                    self.assertIsNone(p[li][co], f"La case de coordonnées {c} ne devrait pas contenir de bille (None)")

    @unittest.skipIf('construirePlateauAllemand' not in globals(), "Constructeur non écrit (config. GERMAN)")
    def test_construirePlateauAllemand(self):
        self.assertTrue(type_plateau(construirePlateauAllemand()))

    @unittest.skipIf('construirePlateauEurope' not in globals(), "Constructeur non écrit (config. EUROPE)")
    def test_construirePlateauEurope(self):
        self.assertTrue(type_plateau(construirePlateauEurope()))

    @unittest.skipIf('construirePlateauDiamant' not in globals(), "Constructeur non écrit (config. DIAMOND)")
    def test_construirePlateauDiamant(self):
        self.assertTrue(type_plateau(construirePlateauDiamant()))

    @unittest.skipIf('construirePlateauAsymetrique' not in globals(), "Constructeur non écrit (config. ASYMMETRIC)")
    def test_construirePlateauAsymetrique(self):
        self.assertTrue(type_plateau(construirePlateauAsymetrique()))

    @unittest.skipIf('getDimensionsPlateau' not in globals(), "Fonction getDimensionsPlateau non écrite")
    def test_getDimensionsPlateau(self):
        fns = [construirePlateauAnglais, construirePlateauAllemand, construirePlateauEurope, construirePlateauDiamant,
               construirePlateauAsymetrique]
        dims = [(7, 7), (9, 9), (7, 7), (9, 9), (8, 8)]
        for fn, dim in zip(fns, dims):
            if fn.__name__ not in globals():
                print("test_getDimensionsPlateau: " + fn.__name__ + " non écrite...")
                continue
            self.assertEqual(dim, getDimensionsPlateau(fn()), f"Les dimensions retournées par {fn.__name__} ne sont pas bonnes ?")

    @unittest.skipIf('getDimensionsPlateau' not in globals(), "Fonction getDimensionsPlateau non écrite")
    def test_QUALITE_getDimensionsPlateau(self):
        self.assertRaises(TypeError, getDimensionsPlateau, "blablabla")
        self.assertRaises(TypeError, getDimensionsPlateau, [ [ 12, 4], [ 42, 56]])

    @unittest.skipIf('construirePlateauAnglais' not in globals() or 'verifierPositionPlateau' not in globals(),
                     "Fonction construirePlateauAnglais ou verifierPositionPlateau non écrite(s)")
    def test_verifierPositionPlateau(self):
        cases = set([(li, co) for li in range(2, 5) for co in range(0, 7)]) | set([(li, co) for li in range(0, 7) for co in range(2, 5)])
        p = construirePlateauAnglais()
        for li in range(-20, 20):
            for co in range(-20, 20):
                self.assertEqual((li, co) in cases, verifierPositionPlateau(p, construirePosition(li, co)),
                                 f"La case {(li, co)} devrait renvoyer {(li, co) in cases} - {cases}")

    @unittest.skipIf('construirePlateauAnglais' not in globals() or 'verifierPositionPlateau' not in globals(),
                     "Fonction construirePlateauAnglais ou verifierPositionPlateau non écrite(s)")
    def test_QUALITE_verifierPositionPlateau(self):
        p = construirePlateauAnglais()
        c = construirePosition(3, 3)
        self.assertRaises(TypeError, verifierPositionPlateau, p, "blablabla")
        self.assertRaises(TypeError, verifierPositionPlateau, "blablabla", c)

    @unittest.skipIf('construirePlateauAnglais' not in globals() or 'getPropertyPlateau' not in globals(),
                     "Fonction construirePlateauAnglais ou getPropertyPlateau non écrite(s)")
    def test_getPropertyPlateau(self):
        cases = set([(li, co) for li in range(2, 5) for co in range(0, 7)]) | set([(li, co) for li in range(0, 7) for co in range(2, 5)])
        p = construirePlateauAnglais()
        vide = (3, 3)
        for li in range(-20, 20):
            for co in range(-20, 20):
                c = li, co
                if c not in cases:
                    self.assertRaises(ValueError, getPropertyPlateau, p, construirePosition(li, co))
                elif c == vide:
                    self.assertEqual(CONST.EMPTY, getPropertyPlateau(p, construirePosition(li, co)),
                                     f"La case {c} est sensée être vide ??")
                else:
                    self.assertEqual(CONST.PEG, getPropertyPlateau(p, construirePosition(li, co)),
                                     f"La case {c} est sensée contenir une bille ??")

    @unittest.skipIf('construirePlateauAnglais' not in globals() or 'getPropertyPlateau' not in globals(),
                     "Fonction construirePlateauAnglais ou getPropertyPlateau non écrite(s)")
    def test_QUALITE_getPropertyPlateau(self):
        p = construirePlateauAnglais()
        c = construirePosition(3, 3)
        self.assertRaises(TypeError, getPropertyPlateau, p, "blablabla")
        self.assertRaises(TypeError, getPropertyPlateau, "blablabla", c)

    def test_getBillePlateau(self):
        cases = set([(li, co) for li in range(2, 5) for co in range(0, 7)]) | set([(li, co) for li in range(0, 7) for co in range(2, 5)])
        p = construirePlateauAnglais()
        vide = (3, 3)
        for li in range(-20, 20):
            for co in range(-20, 20):
                c = li, co
                if c not in cases:
                    self.assertRaises(ValueError, getBillePlateau, p, construirePosition(li, co))
                elif c == vide:
                    self.assertRaises(ValueError, getBillePlateau, p, construirePosition(li, co))
                else:
                    self.assertEqual({CONST.PROPERTY: CONST.PEG}, getBillePlateau(p, construirePosition(li, co)),
                                     f"La case {c} est sensée contenir une bille ??")

    def test_setBillePlateau(self):
        p = construirePlateauAnglais()
        c = construirePosition(3, 3)
        result = [[None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None], [None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None], [{'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}], [{'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}], [{'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}], [None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None], [None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None]]
        self.assertRaises(ValueError, setBillePlateau, p, construirePosition(10,10), construireBille())
        self.assertEqual(construireVide(), setBillePlateau(p, c, construireBille()))
        self.assertEqual(result, p)

    def test_isBillePlateau(self):
        p = construirePlateauAnglais()
        c = construirePosition(3, 3)
        self.assertFalse(isBillePlateau(p, c))
        self.assertTrue(isBillePlateau(p, construirePosition(3,2)))

    def test_isPositionVidePlateau(self):
        p = construirePlateauAnglais()
        c = construirePosition(3, 3)
        self.assertRaises(ValueError, isPositionVidePlateau, p, construirePosition(3,10))
        self.assertTrue(isPositionVidePlateau(p, c))
        self.assertFalse(isPositionVidePlateau(p, construirePosition(3, 2)))

    def test_viderPosition(self):
        p = construirePlateauAnglais()
        c = construirePosition(10, 10)
        result = [[None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None], [None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None], [{'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}], [{'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Vide'}, {'Propriété': 'Vide'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}], [{'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}], [None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None], [None, None, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, {'Propriété': 'Bille'}, None, None]]
        self.assertRaises(ValueError, viderPositionPlateau, p, c)
        viderPositionPlateau(p, construirePosition(3, 2))
        self.assertEqual(p, result)