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


