# Model/Deplacement.py

from Model.Consts import CONST
from Model.Couple import *

#
# Codage du déplacement
#
# Pour coder le déplacement, il faut repérer les pions qui se déplacent.
#
# Les déplacements ne doivent pas être modifiés.
# On n'écrira donc pas de setter
# Ils utilisent des couples quand c'est nécessaire
#
# On a besoin de connaître :
# - Le pion qui va se déplacer : Couple (position, bille) --> clé const.SRC
# - La position destination du pion qui va se déplacer : Tuple(ligne, colonne) --> clé const.DST
# - La liste des pions qui vont disparaître : liste de couples (position, bille)
#   Normalement, un seul pion disparaît à chaque déplacement. Mais dans la suite, on permettra aux pions
#   de pouvoir supprimer 2 ou 3 autres pions à la fois, et les pions qui disparaissent pourront "entraîner"
#   d'autres pions dans leur voisinage.
#


def type_deplacement(dep: dict) -> bool:
    """
    Permet de tester si le paramètre peut correspondre ou non à un déplacement.
    Retourne True si le paramètre est un déplacement, False sinon.

    :param dep: Paramètre à tester
    :return: True si c'est un déplacement, False sinon
    """
    if type(dep) is not dict:
        debug(f"Le paramètre {dep} n'est pas un dictionnaire")
        return False
    if CONST.SRC not in dep or CONST.DST not in dep or CONST.RM_LST not in dep:
        debug(f"Le dictionnaire {dep} ne contient pas une des clés {CONST.SRC}, {CONST.DST} ou {CONST.RM_LST}")
        return False
    if not type_couple(dep[CONST.SRC]) or not type_tuple_position(dep[CONST.DST]):
        debug(f"La source {dep[CONST.SRC]} n'est pas un couple ou la destination {dep[CONST.DST]} n'est pas un tuple de position")
        return False
    wrong = "Erreur !"
    if type(dep[CONST.RM_LST]) is not list:
        debug(f"L'élément {dep[CONST.RM_LST]} n'est pas une liste")
        return False
    if next((wrong for p in dep[CONST.RM_LST] if not type_couple(p)), True) == wrong:
        debug(f"Un des éléments de la liste {dep[CONST.RM_LST]} n'est pas un couple")
        return False
    return True

def construireDeplacement(couple: tuple[tuple[int,int],str], posDestination: dict[str, int], liste: list[tuple[tuple[int,int],str]]) -> dict[str, tuple[int,int] | tuple[tuple[int,int],str] | list[tuple[tuple[int,int],str]]]:
    """
    Construit un déplacement à partir des paramètres
    :param couple: couple correspondant à la bille à déplacer
    :param posDestination: Position de destination de la bille, sous la forme d'un dictionnaire
    :param liste: liste des billes prises
    :return: déplacement sous la forme d'un dictionnaire
    :raise TypeError: le premier paramètre n’est pas un couple
    :raise TypeError: le second paramètre n’est pas une position
    :raise TypeError: le troisième paramètre n’est pas une liste de couples
    """
    if not type_couple(couple):
        raise TypeError("construireDeplacement : le premier paramètre n’est pas un couple.")
    if not type_position(posDestination):
        raise TypeError("construireDeplacement : le second paramètre n’est pas une position")
    for i in range(len(liste)):
        if not type_couple(liste[i]):
            raise TypeError("construireDeplacement : le troisième paramètre n’est pas une liste de couples.")
    return {CONST.SRC : couple, CONST.DST: positionToTuple(posDestination), CONST.RM_LST : liste}

def getSourcePositionDeplacement(deplacement: dict[str, tuple[int,int] | tuple[tuple[int,int],str] | list[tuple[tuple[int,int],str]]]) -> dict[str, int]:
    """
    Permet d'obtenir la position du couple source d'un déplacement
    :param deplacement : Déplacement a traité
    :return: Position du couple source
    :raise TypeError: Le paramètre donné n'est pas un déplacement
    """
    resultat = getPositionCouple(deplacement[CONST.SRC])
    if not type_deplacement(deplacement):
        raise TypeError("getSourcePositionDeplacement : le paramètre n’est pas un déplacement")
    return resultat

def getDestinationPositionDeplacement(deplacement: dict[str, tuple[int,int] | tuple[tuple[int,int],str] | list[tuple[tuple[int,int],str]]]) -> dict[str, int]:
    """
    Permet d'obtenir la position de destination d'un déplacement
    :param deplacement : Déplacement a traité
    :return: Position de destination
    :raise TypeError: Le paramètre donné n'est pas un déplacement
    """
    if not type_deplacement(deplacement):
        raise TypeError("getDestinationPositionDeplacement : le paramètre n’est pas un déplacement")
    resultat = tupleToPosition(deplacement[CONST.DST])
    return resultat

def getListePositionsASupprimerDeplacement(deplacement: dict[str, tuple[int,int] | tuple[tuple[int,int],str] | list[tuple[tuple[int,int],str]]]) -> list[dict[str,int]]:
    """
    Permet d'obtenir la liste des position des billes a supprimer
    :param deplacement: Déplacement a traité
    :return: Liste des position des billes a supprimer
    :raise TypeError: Le paramètre donné n'est pas un déplacement
    """
    if not type_deplacement(deplacement):
        raise TypeError("getListePositionsASupprimerDeplacement : le paramètre n’est pas un déplacement")
    resultat = []
    for i in range(len(deplacement[CONST.RM_LST])):
        resultat.append(tupleToPosition(deplacement[CONST.RM_LST][i][0]))
    print(resultat)
    return resultat
