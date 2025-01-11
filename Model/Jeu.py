# Model/Jeu.py

from Model.Consts import CONST
from Model.Plateau import *
from Model.Position import *

#
# Stockage du jeu consistant en :
# - Un plateau stocké dans la clé const.BOARD
# - Une position désignant la bille à retirer dans la clé const.CENTER
# - Les éventuels axes de symétrie dans la clé const.SYMMETRIES
#


def type_jeu(jeu: dict) -> bool:
    """
    Détermine si le paramètre peut être un jeu ou non

    :param jeu: paramètre à tester
    :return: True si le paramètre est un jeu, False sinon
    """
    if type(jeu) is not dict:
        return False
    if len(jeu) < 4  or CONST.BOARD not in jeu or CONST.CENTER not in jeu or CONST.SYMMETRIES not in jeu\
            or CONST.NAME not in jeu:
        return False
    if jeu[CONST.NAME] not in CONST.CONFIGURATIONS:
        return False
    if not type_plateau(jeu[CONST.BOARD]):
        return False
    if not type_position(jeu[CONST.CENTER]):
        return False
    if jeu[CONST.SYMMETRIES] not in CONST.SYMMETRY_VALUES:
        return False
    return True

def construireJeu(nomPlateau: str) -> dict:
    """
    Construit le jeu du plateau souhaité sous la forme d'un dictionnaire (voir le return)
    :param nomPlateau: nom du plateau a crée
    :return: dictionnaire du jeu, clé CONST.NAME contenant le nom du plateau, CONST.BOARD contenant le plateau, CONST.CENTER contenant la position du centre et CONST.SYMMETRIES contenant si le plateau est symétrique (CONST.ALL) ou asymétrique (CONST.SYMMETRIES)
    :raise TypeError: le paramètre n’est pas une chaîne de caractères
    :raise ValueError: La configuration valeur_paramètre) n’est pas reconnue.
    """
    if not isinstance(nomPlateau, str):
        raise TypeError("construireJeu : le paramètre n’est pas une chaîne de caractères")
    if nomPlateau not in CONST.CONFIGURATIONS:
        raise ValueError("construireJeu : La configuration valeur_paramètre) n’est pas reconnue.")
    asymetrique = CONST.ALL
    if nomPlateau == CONST.ENGLISH:
        plateau = construirePlateauAnglais()
    elif nomPlateau == CONST.GERMAN:
        plateau = construirePlateauAllemand()
    elif nomPlateau == CONST.EUROPE:
        plateau = construirePlateauEurope()
    elif nomPlateau == CONST.DIAMOND:
        plateau = construirePlateauDiamant()
    elif nomPlateau == CONST.ASYMMETRIC:
        plateau = construirePlateauAsymetrique()
        asymetrique = CONST.NONE
    for i in range(len(plateau)):
        for j in range(len(plateau[0])):
            if plateau[i][j] == {'Propriété': 'Vide'}:
                centre = construirePosition(i,j)
    dico = {CONST.NAME: nomPlateau, CONST.BOARD: plateau, CONST.CENTER: centre, CONST.SYMMETRIES: asymetrique}
    return dico

def getNomJeu(jeu: dict) -> str:
    """
    Permet d'obtenir le nom de la configuration du jeu
    :param jeu: Dictionnaire du jeu
    :return: nom du jeu
    :raise TypeError: Le paramètre ne représente pas un jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getNomJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.NAME]

def getCentreJeu(jeu: dict) -> dict[str, int]:
    """
    Permet d'obtenir le centre du jeu
    :param jeu: Dictionnaire du jeu
    :return: centre du jeu
    :raise TypeError: Le paramètre ne représente pas un jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getCentreJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.CENTER]

def getPlateauJeu(jeu: dict) -> list[list[dict[str, str] | None]]:
    """
    Permet d'obtenir le plateau du jeu
    :param jeu: Dictionnaire du jeu
    :return: Plateau du jeu
    :raise TypeError: Le paramètre ne représente pas un jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getPlateauJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.BOARD]

def getSymetriesJeu(jeu: dict) -> str:
    """
    Permet de savoir si le jeu est symétrique ou non
    :param jeu: Dictionnaire du jeu
    :return: Symétrie du jeu (CONST.ALL si symétrique, CONST.NONE sinon)
    :raise TypeError: Le paramètre ne représente pas un jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getSymetriesJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.SYMMETRIES]

def getScoreJeu(jeu: dict) -> int:
    """
    Permet de calculer le score d'un jeu
    :param jeu: Jeu a traité
    :return: Score du jeu
    :raise TypeError: le paramètre n'est pas un jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getScoreJeu : le paramètre n'est pas un jeu")
    return getScorePlateau(getPlateauJeu(jeu), getCentreJeu(jeu))
