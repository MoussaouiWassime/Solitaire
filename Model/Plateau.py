from random import random, shuffle

from Model.Deplacement import *
from Model.Position import *
from Model.debug import debug


#
# Le plateau représente la grille où sont placées les billes (pegs).
# Il constitue le coeur du jeu car c'est dans ce fichier
# où vont être programmées toutes les règles du jeu.
#
# Un plateau sera simplement une liste de liste.
#
# Pour simplifier l'implémentation, on imposera que toutes les lignes possèdent
# le même nombre de cases (tableau 2D régulier).
#
# Les cases du plateau ne pourront contenir que None pour indiquer une case qui n'existe pas
# ou une "bille".
#
# Un emplacement vide est une bille contenant la propriété const.EMPTY ! (Se rappeler que None ne
# désigne pas une case vide mais une "case inexistante").
#

def type_plateau(plateau: list[list[dict[str, str] | None]]) -> bool:
    """
    Permet de vérifier que le paramètre correspond à un plateau.
    Renvoie True si c'est le cas, False sinon.

    :param plateau: Objet qu'on veut tester
    :return: True s'il correspond à un plateau, False sinon
    """
    if type(plateau) is not list:
        return False
    wrong = "Erreur !"
    if len(plateau) == 0:
        return False
    if type(plateau[0]) is not list:
        return False
    n_c = len(plateau[0])
    if next((wrong for line in plateau if type(line) is not list or len(line) != n_c), True) == wrong:
        return False
    if next((wrong for line in plateau for c in line if c is not None and not type_bille(c)), True) == wrong:
        return False
    return True

def construirePlateauAnglais() -> list[list[dict | None]]:
    """
    Construit un Plateau Anglais
    :return: Plateau Anglais
    """
    plateau = []
    for i in range(7):
        ligne = []
        for j in range(7):
            if i in [0, 1, 5, 6] and j in [0, 1, 5, 6]:
                ligne.append(None)
            else:
                ligne.append(construireBille())
        plateau.append(ligne)
    plateau[3][3]=construireVide()
    return plateau

def construirePlateauAllemand() -> list[list[dict | None]]:
    """
    Construit un Plateau Allemand
    :return: Plateau Allemand
    """
    plateau = []
    for i in range(9):
        ligne = []
        for j in range(9):
            if i in [0, 1, 2, 6, 7, 8] and j in [0, 1, 2, 6, 7, 8]:
                ligne.append(None)
            else:
                ligne.append(construireBille())
        plateau.append(ligne)
    plateau[4][4]=construireVide()
    return plateau

def construirePlateauEurope() -> list[list[dict | None]]:
    """
    Construit un Plateau Europe
    :return: Plateau Europe
    """
    plateau = []
    for i in range(7):
        ligne = []
        for j in range(7):
            if (i in [0, 6] and j in [0, 1, 5, 6]) or (i in [1, 5] and j in [0, 6]):
                ligne.append(None)
            else:
                ligne.append(construireBille())
        plateau.append(ligne)
    plateau[2][3] = construireVide()
    return plateau

def construirePlateauAsymetrique() -> list[list[dict | None]]:
    """
    Construit un Plateau Asymetrique
    :return: Plateau Asymetrique
    """
    plateau = []
    for i in range(8):
        ligne = []
        for j in range(8):
            if i in [0, 1, 2, 6, 7] and j in [0, 1, 5, 6, 7]:
                ligne.append(None)
            else:
                ligne.append(construireBille())
        plateau.append(ligne)
    plateau[4][3] = construireVide()
    return plateau

def construirePlateauDiamant() -> list[list[dict | None]]:
    """
    Construit un Plateau Diamant
    :return: Plateau Diamant
    """
    plateau = []
    for i in range(9):
        ligne = []
        for j in range(9):
            if i + j < 4 or i + j > 12 or i - j > 4 or j - i > 4:
                ligne.append(None)
            else:
                ligne.append(construireBille())
        plateau.append(ligne)
    plateau[4][4] = construireVide()
    return plateau

def getDimensionsPlateau(plateau:list[list[dict | None]]) -> tuple[int, int]:
    """
    Permet d'obtenir les dimensions d'un plateau sous forme de tuple
    :param plateau: Plateau a traité
    :return: Dimension du Plateau (Premier Element nb Ligne, second nb Colonnes)
    :raise ValueError: le paramètre n’est pas un plateau
    """
    if not type_plateau(plateau):
        raise TypeError("getDimensionsPlateau : le paramètre n’est pas un plateau")
    return len(plateau), len(plateau[0])

def verifierPositionPlateau(plateau:list[list[dict | None]], position:dict) -> bool:
    """
    Vérifie si la position existe sur le Plateau et retourne un Booléen
    :param plateau: Plateau a traité
    :param position: Position a vérifié
    :return: True si existe, False sinon
    :raise TypeError: le second paramètre n'est pas une position
    """
    resultat = False
    if not type_position(position):
        raise TypeError("verifierPositionPlateau : le second paramètre n'est pas une position")

    dim = getDimensionsPlateau(plateau)
    ligne = getLignePosition(position)
    colonne = getColonnePosition(position)
    if 0 <= ligne < dim[0] and 0 <= colonne < dim[1]:
        if plateau[ligne][colonne] is not None:
            resultat = True
    return resultat

def getPropertyPlateau(plateau: list[list[dict | None]], position:dict) -> CONST.PROPERTIES:
    """
    Permet d'obtenir la propriété de la bille sur le plateau fourni a la position demandé
    :param plateau: Plateau contenant la bille
    :param position: Position de la bille
    :return: Propriété de la bille
    :raise ValueError: La position est en dehors du plateau
    """
    dim = getDimensionsPlateau(plateau)
    ligne = getLignePosition(position)
    colonne = getColonnePosition(position)
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getPropertyPlateau: La position est en dehors du plateau")
    else:
        return getPropertyBille(plateau[ligne][colonne])

def afficherPlateau(plateau: list[list[dict[str, str] | None]]) -> None:
    """
    Affiche le plateau fourni
    :param plateau: Plateau a affiché
    :return: None
    """
    dim = getDimensionsPlateau(plateau)
    lettre = "ABCDEFGHIJKKLMNOPQRSTUVWXYZ"
    chaine = ""
    for i in range(dim[0]):
        ligne = lettre[i] + " "
        for j in range(dim[1]):
            position = construirePosition(i,j)
            if verifierPositionPlateau(plateau, position):
                if getPropertyPlateau(plateau, construirePosition(i,j)) == CONST.PEG:
                    ligne+= "O" + " "
                elif getPropertyPlateau(plateau, construirePosition(i,j)) == CONST.EMPTY:
                    ligne+= "." + " "
            else:
                ligne+= "  "
        chaine+=ligne + "\n"
    num = "  "
    for k in range(dim[0]):
        num += str(k+1) + " "
    chaine+=num
    print(chaine)


