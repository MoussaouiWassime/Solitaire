import pygame
from View.PegSolitaire import PegSolitaire

# Essais graphiques
#



# Calcul de la taille de la fenêtre
# Nombre de cellules
CELL_LINE_COUNT = 16
CELL_COLUMN_COUNT = 16

# controller = Controller(CELL_LINE_COUNT, CELL_COLUMN_COUNT)
solitaire = PegSolitaire(None)

solitaire.play()


