import unittest
import sys

sys.path.insert(0, "..")

# Inclusion des tests à effectuer

from TestPosition import TestPosition
from TestBille import TestBille
from TestCouple import TestCouple
from TestPlateau import TestPlateau
from TestJeu import TestJeu
from TestDeplacement import TestDeplacement

if __name__ == '__main__':
    unittest.main()

