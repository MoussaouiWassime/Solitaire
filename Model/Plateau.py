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


def getBillePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> dict[str, str]:
    """
    Permet d'obtenir la bille à la position demandée sur le plateau fourni
    :param plateau: Plateau contenant la bille
    :param position: Position de la bille
    :return: Bille
    :raise TypeError: Le premier paramètre n'est pas un plateau
    :raise ValueError: La position est en dehors du plateau
    :raise ValueError: il n’y pas de bille en position donnée
    """
    ligne = getLignePosition(position)
    colonne = getColonnePosition(position)
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getBillePlateau: La position est en dehors du plateau")
    if getPropertyBille(plateau[ligne][colonne]) == CONST.EMPTY:
        raise ValueError("getBillePlateau: Il n’y pas de bille en position donnée")
    else:
        return plateau[ligne][colonne]

def setBillePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int], bille: dict[str, str]) -> dict[str, str]:
    """
    Défini la bille à la position demandée sur le plateau fourni a la nouvelle bille fournie en paramètre
    :param plateau: Plateau à traité
    :param position:  Position de la bille a modifié
    :param bille: Bille à définir
    :return: Ancienne bille à la position fournie
    :raise ValueError: La position est en dehors du plateau
    :raise TypeError: Le paramètre n’est pas une bille
    """
    if not type_bille(bille):
        raise TypeError("setBillePlateau : Le paramètre n’est pas une bille")
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("setBillePlateau: La position est en dehors du plateau")
    ligne = getLignePosition(position)
    colonne = getColonnePosition(position)
    temp = plateau[ligne][colonne]
    plateau[ligne][colonne] = bille
    return temp

def isBillePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> bool:
    """
    Vérifie s'il y a une bille à la position fournie
    :param plateau: plateau a traité
    :param position: Position à vérifier
    :return: True s'il y a une bille à la position, false sinon. Retourne false si la position n'existe pas.
    """
    ligne = getLignePosition(position)
    colonne = getColonnePosition(position)
    return verifierPositionPlateau(plateau, position) and plateau[ligne][colonne] != construireVide() and plateau[ligne][colonne] != None

def isPositionVidePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> bool:
    """
    Vérifie s'il y a du vide à la position fournie
    :param plateau: plateau a traité
    :param position: Position à vérifier
    :return: True s'il y a du vide à la position, false sinon
    :raise ValueError: La position est en dehors du plateau
    """
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("isPositionVidePlateau : La position est en dehors du plateau")
    ligne = getLignePosition(position)
    colonne = getColonnePosition(position)
    return plateau[ligne][colonne] == construireVide()

def viderPositionPlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> None:
    """
    Vide le plateau à la position demandée
    :param plateau: Plateau a traité
    :param position: Position a vidé
    :return: None
    :raise ValueError: La position est en dehors du plateau
    """
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("isPositionVidePlateau : La position est en dehors du plateau")
    ligne = getLignePosition(position)
    colonne = getColonnePosition(position)
    plateau[ligne][colonne] = construireVide()
    return None

def getDeplacementPlateau(plateau: list[list[dict[str, str] | None]], positionSource: dict[str, int], positionDest: dict[str, int]) -> dict[str, tuple[int,int] | tuple[tuple[int,int],str] | list[tuple[tuple[int,int],str]]] | None:
    """
    Génère un déplacement à partir des paramètres si possible, renvoie None sinon
    :param plateau: Plateau a traité
    :param positionSource: Position de départ de la bille
    :param positionDest: Position d'arriver de la bille
    :return: Déplacement si possible, None sinon
    """
    deplacement = None
    ligneSource = getLignePosition(positionSource)
    colonneSource = getColonnePosition(positionSource)
    ligneDest = getLignePosition(positionDest)
    colonneDest = getColonnePosition(positionDest)
    positionsBilleIntermediaires = []
    billeASupprimer = []
    if isBillePlateau(plateau, positionSource) and isPositionVidePlateau(plateau, positionDest):
        if ligneSource == ligneDest or colonneSource == colonneDest:
            distance = max(abs(ligneSource - ligneDest), abs(colonneSource - colonneDest))
            propBilleSource = getPropertyBille(plateau[ligneSource][colonneSource])
            maxDistance = 2
            if propBilleSource == CONST.TWO:
                maxDistance = 3
            elif propBilleSource == CONST.THREE:
                maxDistance = 4
            if 2 <= distance and distance <= maxDistance:
                valide = True
                i = 1
                while i < distance and valide:
                    ligneMilieu = ligneSource + i * (ligneDest - ligneSource) // distance
                    colonneMilieu = colonneSource + i * (colonneDest - colonneSource) // distance
                    positionMilieu = construirePosition(ligneMilieu, colonneMilieu)

                    if isBillePlateau(plateau, positionMilieu):
                        positionsBilleIntermediaires.append(positionMilieu)
                        if getPropertyBille(getBillePlateau(plateau, positionMilieu)) == CONST.VERTICAL:
                            posA = construirePosition(ligneMilieu + 1, colonneMilieu)
                            posB = construirePosition(ligneMilieu - 1, colonneMilieu)
                            if isBillePlateau(plateau, posA):
                                positionsBilleIntermediaires.append(posA)
                            if isBillePlateau(plateau, posB):
                                positionsBilleIntermediaires.append(posB)
                            if posA == positionDest:
                                posATuple = positionToTuple(posA)
                                billeASupprimer.append((posATuple, propBilleSource))
                            if posB == positionDest:
                                posBTuple = positionToTuple(posB)
                                billeASupprimer.append((posBTuple, propBilleSource))
                        if getPropertyBille(getBillePlateau(plateau, positionMilieu)) == CONST.HORIZONTAL:
                            posA = construirePosition(ligneMilieu, colonneMilieu + 1)
                            posB = construirePosition(ligneMilieu, colonneMilieu - 1)
                            if isBillePlateau(plateau, posA):
                                positionsBilleIntermediaires.append(posA)
                            if isBillePlateau(plateau, posB):
                                positionsBilleIntermediaires.append(posB)
                            if posA == positionDest:
                                posATuple = positionToTuple(posA)
                                billeASupprimer.append((posATuple, propBilleSource))
                            if posB == positionDest:
                                posBTuple = positionToTuple(posB)
                                billeASupprimer.append((posBTuple, propBilleSource))
                        if getPropertyBille(getBillePlateau(plateau, positionMilieu)) == CONST.BOTH:
                            posA = construirePosition(ligneMilieu + 1, colonneMilieu)
                            posB = construirePosition(ligneMilieu - 1, colonneMilieu)
                            posC = construirePosition(ligneMilieu, colonneMilieu + 1)
                            posD = construirePosition(ligneMilieu, colonneMilieu - 1)
                            if isBillePlateau(plateau, posA):
                                positionsBilleIntermediaires.append(posA)
                            if isBillePlateau(plateau, posB):
                                positionsBilleIntermediaires.append(posB)
                            if isBillePlateau(plateau, posC):
                                positionsBilleIntermediaires.append(posC)
                            if isBillePlateau(plateau, posD):
                                positionsBilleIntermediaires.append(posD)
                            if posA == positionDest:
                                posATuple = positionToTuple(posA)
                                billeASupprimer.append((posATuple, propBilleSource))
                            if posB == positionDest:
                                posBTuple = positionToTuple(posB)
                                billeASupprimer.append((posBTuple, propBilleSource))
                            if posC == positionDest:
                                posCTuple = positionToTuple(posC)
                                billeASupprimer.append((posCTuple, propBilleSource))
                            if posD == positionDest:
                                posDTuple = positionToTuple(posD)
                                billeASupprimer.append((posDTuple, propBilleSource))
                    i+= 1
                if len(positionsBilleIntermediaires) == 0:
                    valide = False
                for i in range(len(positionsBilleIntermediaires)):
                    positionATraiter = positionsBilleIntermediaires[i]
                    ligneBille = getLignePosition(positionATraiter)
                    colonneBille = getColonnePosition(positionATraiter)
                    if getPropertyBille(getBillePlateau(plateau, positionATraiter)) == CONST.VERTICAL:
                        posA = construirePosition(ligneBille + 1, colonneBille)
                        posB = construirePosition(ligneBille - 1, colonneBille)
                        if isBillePlateau(plateau, posA):
                            positionsBilleIntermediaires.append(posA)
                        if isBillePlateau(plateau, posB):
                            positionsBilleIntermediaires.append(posB)
                    if getPropertyBille(getBillePlateau(plateau, positionATraiter)) == CONST.HORIZONTAL:
                        posA = construirePosition(ligneBille, colonneBille + 1)
                        posB = construirePosition(ligneBille, colonneBille - 1)
                        if isBillePlateau(plateau, posA):
                            positionsBilleIntermediaires.append(posA)
                        if isBillePlateau(plateau, posB):
                            positionsBilleIntermediaires.append(posB)
                    if getPropertyBille(getBillePlateau(plateau, positionATraiter)) == CONST.BOTH:
                        posA = construirePosition(ligneBille + 1, colonneBille)
                        posB = construirePosition(ligneBille - 1, colonneBille)
                        posC = construirePosition(ligneBille, colonneBille + 1)
                        posD = construirePosition(ligneBille, colonneBille - 1)
                        if isBillePlateau(plateau, posA):
                            positionsBilleIntermediaires.append(posA)
                        if isBillePlateau(plateau, posB):
                            positionsBilleIntermediaires.append(posB)
                        if isBillePlateau(plateau, posC):
                            positionsBilleIntermediaires.append(posC)
                        if isBillePlateau(plateau, posD):
                            positionsBilleIntermediaires.append(posD)
                if valide:
                    billeDeplacer = getBillePlateau(plateau, positionSource)
                    propBilleDeplacer = getPropertyBille(billeDeplacer)
                    couple = (positionToTuple(positionSource), propBilleDeplacer)
                    for pos in positionsBilleIntermediaires:
                        positionTuple = positionToTuple(pos)
                        proprieteBille = getPropertyBille(getBillePlateau(plateau, pos))
                        billeASupprimer.append((positionTuple, proprieteBille))
                        deplacement = construireDeplacement(couple, positionDest, billeASupprimer)
    return deplacement



def appliquerDeplacementPlateau(plateau: list[list[dict[str, str] | None]], deplacement: dict[str, tuple[int,int] | tuple[tuple[int,int],str] | list[tuple[tuple[int,int],str]]]) -> None:
    """
    Applique le déplacement fourni en paramètre sur le plateau, ne renvoie rien
    :param plateau: Plateau a traité
    :param deplacement: Déplacement a appliqué
    :return: None
    """
    posSource = getSourcePositionDeplacement(deplacement)
    posDest = getDestinationPositionDeplacement(deplacement)
    billeSource = getBillePlateau(plateau, posSource)
    viderPositionPlateau(plateau, posSource)
    setBillePlateau(plateau, posDest, billeSource)
    posSupprimer = getListePositionsASupprimerDeplacement(deplacement)
    for position in posSupprimer:
        viderPositionPlateau(plateau, position)
    return None

def annulerDeplacementPlateau(plateau: list[list[dict[str, str] | None]], deplacement: dict[str, tuple[int, int] | tuple[tuple[int, int], str] | list[tuple[tuple[int, int], str]]]) -> None:
    """
    Annule le déplacement fourni en paramètre sur le plateau, ne renvoie rien
    :param plateau: Plateau a traité
    :param deplacement: Déplacement a annulé
    :return: None
    """
    liste = deplacement[CONST.RM_LST]
    for couple in liste:
        setBillePlateau(plateau, getPositionCouple(couple), getBilleCouple(couple))

    viderPositionPlateau(plateau, tupleToPosition(deplacement[CONST.DST]))
    coupleBille = deplacement[CONST.SRC]
    setBillePlateau(plateau, getPositionCouple(coupleBille), getBilleCouple(coupleBille))
    return None

def chercherDeplacementsPlateau(plateau: list[list[dict[str, str] | None]]) -> list:
    """
    cherche les déplacements possible sur le plateau fourni
    :param plateau: plateau a traité
    :return: liste des déplacements possibles
    """
    liste = []
    for ligne in range(len(plateau)):
        for colonne in range(len(plateau[ligne])):
            positionSource = construirePosition(ligne, colonne)
            if isBillePlateau(plateau, positionSource):
                proprieteBille = getPropertyBille(getBillePlateau(plateau, positionSource))
                maxDistance = 2
                if proprieteBille == CONST.TWO:
                    maxDistance = 3
                elif proprieteBille == CONST.THREE:
                    maxDistance = 4
                for distance in range(2, maxDistance + 1):
                    directions = [(distance, 0), (-distance, 0), (0, distance), (0, -distance)]
                    for dx, dy in directions:
                        positionDestination = construirePosition(ligne + dy, colonne + dx)
                        if verifierPositionPlateau(plateau, positionDestination):
                            deplacement = getDeplacementPlateau(plateau, positionSource, positionDestination)
                            if deplacement is not None:
                                liste.append(deplacement)
    return liste


def getScorePlateau(plateau: list[list[dict[str, str] | None]], centre: dict[str, int]) -> int:
    """
    Permet de calculer le score d'un plateau à partir du centre
    :param plateau:  plateau a traité
    :param centre: centre du plateau
    :return: Score du plateau
    :raise TypeError: le premier paramètre n'est pas un plateau
    :raise TypeError: le second paramètre n'est pas une position
    """
    if not type_plateau(plateau):
        raise TypeError("getScorePlateau : le premier paramètre n’est pas un plateau")
    if not type_position(centre):
        raise TypeError("getScorePlateau : le second paramètre n'est pas une position")
    score = 0
    ligneCentre = getLignePosition(centre)
    colonneCentre = getColonnePosition(centre)
    for ligne in range(len(plateau)):
        for colonne in range(len(plateau[ligne])):
            pos = construirePosition(ligne, colonne)
            if verifierPositionPlateau(plateau, pos) and isBillePlateau(plateau, pos):
                score += abs(ligne - ligneCentre) + abs(colonne - colonneCentre)
    return score

def getPositionBillesPlateau(plateau: list[list[dict[str, str] | None]]) -> list[tuple[int, int]]:
    """
    Permet d'obtienir la liste des positions des billes du plateau
    :param plateau: plateau a traité
    :return: liste des positions des billes du plateau
    :raise TypeError: le paramètre n’est pas un plateau
    """
    if not type_plateau(plateau):
        raise TypeError("getPositionBillesPlateau : le paramètre n’est pas un plateau")
    liste = []
    for ligne in range(len(plateau)):
        for colonne in range(len(plateau[ligne])):
            pos = construirePosition(ligne, colonne)
            if verifierPositionPlateau(plateau, pos) and isBillePlateau(plateau, pos):
                liste.append(positionToTuple(pos))
    return liste

def modifierPropertyPlateau(plateau: list[list[dict[str, str] | None]], lstPosition: list[tuple[int, int]], n: int, propBille: str, boolen: bool) -> None:
    """
    Permet de modifier les propriétés de n billes d'un plateau. Si le boolen est à True, supprime de la liste toutes les positions voisines horizontalement et verticalement. Ne retourne rien
    :param plateau: plateau a modifié
    :param lstPosition: liste des positions des billes du plateau
    :param n: nombre de billes a modifié
    :param propBille: propriété de bille à mettre
    :param boolen: booleen
    :return: None
    """
    nbModification = 0
    while nbModification < n and len(lstPosition) > 0:
        dernierIndice = len(lstPosition)-1
        pos = tupleToPosition(lstPosition[dernierIndice])
        ligne = getLignePosition(pos)
        colonne = getColonnePosition(pos)
        if verifierPositionPlateau(plateau, pos):
            setPropertyBille(plateau[ligne][colonne], propBille)
            nbModification += 1
        del lstPosition[dernierIndice]
        if boolen:
            voisins = [construirePosition(ligne + 1, colonne), construirePosition(ligne - 1, colonne), construirePosition(ligne, colonne + 1), construirePosition(ligne, colonne - 1)]
            for voisin in voisins:
                voisinTuple = positionToTuple(voisin)
                if voisinTuple in lstPosition:
                    lstPosition.remove(voisinTuple)
    return None

def setModeAvancePlateau(plateau: list[list[dict[str, str] | None]], mode: str, pourcentage: float) -> None:
    """
    Permet de passer un plateau dans un mode avancé
    :param plateau: Plateau a traité
    :param mode: Mode de jeu
    :param pourcentage: Pourcentage de bille spéciale
    :return: None
    :raise TypeError: le premier paramètre n’est pas un plateau
    :raise ValueError: le troisième paramètre doit être un pourcentage compris entre 0 et 1
    """
    if not type_plateau(plateau):
        raise TypeError("setModeAvancePlateau : le premier paramètre n’est pas un plateau")
    if pourcentage < 0 or pourcentage > 1:
        raise ValueError("setModeAvancePlateau : le troisième paramètre doit être un pourcentage compris entre 0 et 1")
    p = random() * pourcentage
    lstPosBille = getPositionBillesPlateau(plateau)
    shuffle(lstPosBille)
    n = round(len(lstPosBille) * p)
    if mode == CONST.ADVANCED_1_MODE:
        modifierPropertyPlateau(plateau, lstPosBille, (2/3)*n, CONST.TWO,True)
        modifierPropertyPlateau(plateau, lstPosBille, (1/3)*n, CONST.THREE, True)
    elif mode == CONST.ADVANCED_2_MODE:
        modifierPropertyPlateau(plateau, lstPosBille, (2/5) * n, CONST.HORIZONTAL, True)
        modifierPropertyPlateau(plateau, lstPosBille, (2/5) * n, CONST.VERTICAL, True)
        modifierPropertyPlateau(plateau, lstPosBille, (1/5) * n, CONST.BOTH, True)
    elif mode == CONST.FULL_ADVANCED_MODE:
        modifierPropertyPlateau(plateau, lstPosBille, (10 / 30) * n, CONST.TWO, True)
        modifierPropertyPlateau(plateau, lstPosBille, (5 / 30) * n, CONST.THREE, True)
        modifierPropertyPlateau(plateau, lstPosBille, (6 / 30) * n, CONST.HORIZONTAL, True)
        modifierPropertyPlateau(plateau, lstPosBille, (6 / 30) * n, CONST.VERTICAL, True)
        modifierPropertyPlateau(plateau, lstPosBille, (3 / 30) * n, CONST.BOTH, True)
    return None
