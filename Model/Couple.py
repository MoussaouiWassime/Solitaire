# Model/Couple.py

from Model.Consts import CONST
from Model.Position import *
from Model.Bille import *


#
# Un Couple représente le couple (position, bille)
#  où :
#  - position : contient la position de la bille
#  - bille : contient la propriété de la bille
#
# On aurait pu appeler le couple CouplePositionBille.
# Par souci de simplification, on ne l'appelle que 'Couple'
#
# Un 'Couple' ne DOIT PAS ETRE MODIFIABLE !
# En effet, les Couples seront utilisés pour mémoriser des déplacements.
# Cela permettra d'annuler les déplacements effectués. Il est donc essentiel
# qu'un déplacement mémorisé ne puisse être modifié accidentellement.
#
# Pour cela, un Couple contiendra uniquement des tuples qui sont non modifiables.
#

#
# Un couple contient donc : ( (ligne, colonne), propriété ) avec :
#  (ligne, colonne) : position de la bille
#  propriété : Propriété de la bille
#


def type_couple(couple: tuple[tuple[int, int], str]) -> bool:
    """
    Permet de déterminer si le paramètre est un Couple ou non

    :param couple: objet à tester
    :return: True si c'est un Couple, False sinon
    """
    if type(couple) is not tuple:
        debug(f"Le paramètre {couple} n'est pas un tuple")
        return False
    if len(couple) != 2:
        debug(f"Le tuple {couple} ne contient pas deux éléments")
        return False
    if not type_tuple_position(couple[0]):
        debug(f"Le premier composant {couple[0]} du tuple {couple} n'est pas un tuple de position")
        return False
    if couple[1] not in CONST.PROPERTIES:
        debug(f"Le second composant {couple[1]} du tuple {couple} n'est pas reconnu comme une propriété {CONST.PROPERTIES}")
        return False
    return True


def construireCouple(position: dict, bille: dict) -> tuple[tuple[int, int], str]:
    """
    Construit un couple (Position, bille) à partir des paramètres.

    :param position: Position de la bille
    :param bille: Bille
    :return: Couple (position, bille) non modifiable
    :raise TypeError: Si un des paramètres n'est pas du bon type
    """
    if not type_position(position):
        raise TypeError("Le premier paramètre n'est pas une position")
    if not type_bille(bille):
        raise TypeError("Le second paramètre n'est pas une bille")
    return positionToTuple(position), getPropertyBille(bille)


def getTuplePositionCouple(couple: tuple[tuple[int, int], str]) -> tuple[int, int]:
    """
    Méthode de simplification permettant d'obtenir la position sous la forme d'un Tuple.
    A utiliser avec parcimonie....

    :param couple: Couple dont on veut avoir la position
    :return: Position sous forme de tuple
    :raise TypeError: Si le paramètre n'est pas un Couple
    """
    if not type_couple(couple):
        raise TypeError("Le paramètre n'est pas un couple")
    return couple[0]


def getPositionCouple(couple: tuple[tuple[int, int], str]) -> dict[str, int]:
    """
    Retourne la position contenue dans le couple passé en paramètre

    :param couple: Couple position, bille
    :return: Position du couple
    :raise TypeError: Si le paramètre n'est pas un Couple
    """
    (li, co) = getTuplePositionCouple(couple)
    return construirePosition(li, co)


def getPropertyCouple(couple: tuple[tuple[int, int], str]) -> str:
    """
    Méthode de simplification permettant d'obtenir la propriété de la bille
    A utiliser avec parcimonie...

    :param couple: Couple dont on veut récupérer la propriété de la bille
    :return: Propriété de la bille
    :raise TypeError: Si le paramètre n'est pas un couple
    """
    if not type_couple(couple):
        raise TypeError("Le paramètre n'est pas un couple")
    return couple[1]


def getBilleCouple(couple: tuple[tuple[int, int], str]) -> dict[str, str]:
    """
    Retourne la bille du couple

    :param couple: Couple concerné
    :return: Bille
    :raise TypeError: Si le paramètre n'est pas une bille
    """
    return construireBille(getPropertyCouple(couple))




