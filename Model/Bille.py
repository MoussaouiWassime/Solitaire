# Model/Bille.py
#

from Model.Consts import CONST
from Model.debug import debug

#
# La bille
#
# L'objet bille va représenter à la fois la bille du jeu et le "trou" sans bille !
#
# La bille sera représentée par un dictionnaire.
# Une bille pourra être :
#   - vide (absence de bille) : CONST.EMPTY
#   - normale : CONST.PEG
#   - bille pouvant passer par-dessus au plus deux billes : CONST.TWO
#   - bille pouvant passer par-dessus au plus trois billes : CONST.THREE
#   - bille entraînant ses voisines de gauche et droite dans la suppression : CONST.HORIZONTAL
#   - bille entraînant ses voisines de bas et haut dans la suppression : CONST.VERTICAL
#   - bille entraînant toutes ses voisines (gauche, droite, bas et haut) dans la suppression : CONST.BOTH
# Cet état est sauvegardé dans la clé :
#   - CONST.PROPERTY
#
# Toutes les propriétés possibles sont énumérées dans l'ensemble' CONST.PROPERTIES
#


def type_bille(bille: dict) -> bool:
    """
    Permet de vérifier si l'argument peut correspondre ou non à une bille

    :param bille: Objet dont on veut tester le type
    :return: True s'il s'agit d'une bille, False sinon.
    """
    if type(bille) is not dict:
        debug(f"La bille {bille} n'est pas un dictionnaire")
        return False
    if CONST.PROPERTY not in bille:
        debug("La clé const.PROPERTY n'est pas dans le dictionnaire")
        return False
    if bille[CONST.PROPERTY] not in CONST.PROPERTIES:
        debug(f"La valeur {bille[CONST.PROPERTY]} ne fait pas partie des propriétés {CONST.PROPERTIES}")
        return False
    return True

def construireBille(prop: str = CONST.PEG) -> dict[str, str]:
    """
    Reçoit une propriété et construit une bille construite avec cette propriété.
    :param prop: Une propriété
    :return: Une bille construite avec cette propriété
    :raise TypeError: Le paramètre n'est pas une chaîne de caractère
    :raise ValueError: Le paramètre n'est pas une propriété
    """
    if not isinstance(prop, str):
        raise TypeError("construireBille : Le paramètre n'est pas une chaîne de caractères")
    if prop not in CONST.PROPERTIES:
        raise ValueError(f"construireBille : la propriété {prop} n'est pas reconnue")
    return {CONST.PROPERTY: prop}

def construireVide() -> dict[str, str]:
    """
    Construit une bille dont la propriété est CONST.EMPTY (bille vide)
    :return: Retourne une bille dont la propriété est CONST.EMPTY
    """
    return {CONST.PROPERTY: CONST.EMPTY}

def getPropertyBille(bille: dict[str, str]) -> CONST.PROPERTIES:
    """
    Permet d'obtenir la propriété de la bille fourni en paramètre
    :param bille: Bille de type dict ayant pour clé CONST.PROPERTIES et en valeur une propriété
    :return: Propriété de la bille
    :raise TypeError: Le paramètre n’est pas une bille
    """
    if not type_bille(bille):
        raise TypeError("getPropertyBille : Le paramètre n’est pas une bille")
    return bille[CONST.PROPERTY]

def setPropertyBille(bille: dict[str, str], prop: str) -> None:
    """
    Permet de mettre la propriété de la bille a la valeur fourni en paramètre
    :param bille: bille a modifié
    :param prop: nouvelle propriété de la bille
    :return: None
    :raise TypeError: Le premier paramètre n’est pas une bille
    :raise TypeError: Le second paramètre n'est pas une chaîne de caractères.
    :raise ValueError: Le second paramètre n'est pas une propriété
    """
    if not type_bille(bille):
        raise TypeError("setPropertyBille : Le premier paramètre n’est pas une bille")
    if not isinstance(prop, str):
        raise TypeError("setPropertyBille : Le second paramètre n'est pas une chaîne de caractères.")
    if prop not in CONST.PROPERTIES:
        raise ValueError(f"setPropertyBille : Le second paramètre {prop} n'est pas une propriété")
    bille[CONST.PROPERTY] = prop
    return None
