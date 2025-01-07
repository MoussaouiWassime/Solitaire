# Model/Consts.py



#
# Essai d'implémentation de 'constantes'
# en Python
#

class Consts:
    __first = False

    def __init__(self):
        # Vérification du singleton
        if Consts.__first:
            raise RuntimeError("La classe Consts ne peut être instanciée qu'une seule fois !!")
        Consts.__first = True

        # Constantes définissant l'état d'une bille
        # Remarque : Une bille ne peut avoir qu'une seule propriété à la fois.
        #            Pas de combinaison possible...
        self._EMPTY = "Vide"
        self._PEG = "Bille"
        self._TWO = "Deux"  # Possibilité de passer par-dessus au plus deux billes à la fois
        self._THREE = "Trois"  # Possibilité de passer par-dessus au plus trois billes à la fois
        self._HORIZONTAL = "Horizontal"  # Suppression des billes à gauche et à droite si bille supprimée
        self._VERTICAL = "Vertical"  # Suppression des billes au-dessus et en-dessous si bille supprimée
        self._BOTH = "Horizontal|Vertical"  # Suppression des billes à gauche, à droite, en haut et en bas si bille supprimée
        # Ensemble des valeurs possibles pour la propriété d'une bille
        self._PROPERTIES = { self._EMPTY, self._PEG, self._TWO, self._THREE, self._HORIZONTAL, self._VERTICAL,
                             self._BOTH}

        # Clé du dictionnaire contenant la propriété de la bille
        self._PROPERTY = "Propriété"

        # Position
        self._NLINE = "Numéro de ligne"
        self._NCOL = "Numéro de colonne"
        #

        # Constantes du dictionnaire représentant le plateau
        self._NAME = "Nom du plateau"
        self._BOARD = "Plateau de billes"
        self._CENTER = "Centre du plateau"
        self._SYMMETRIES = "Axes de symétrie"
        # Axes de symétrie :
        # On reprend les constantes des billes
        self._NONE = "Aucun"
        # self._HORIZONTAL # Symétrie selon l'axe horizontal
        # self._VERTICAL # Symétrie selon l'axe vertical
        self._DIRECT_DIAG = "Symétrie Axe à 45°"
        self._INDIRECT_DIAG = "Symétrie Axe à -45°"

        self._DIRECT_ROTATE90 = "Rotation à 90°"
        self._INDIRECT_ROTATE90 = "Rotation à -90°"
        self._ROTATE180 = "Rotation à 180°"
        self._ALL = "Les 7 symétries"

        self._SYMMETRY_VALUES = (None, self._NONE, self._HORIZONTAL, self._VERTICAL, self._DIRECT_DIAG,
                                 self._INDIRECT_DIAG, self._DIRECT_ROTATE90, self._INDIRECT_ROTATE90,
                                 self._ROTATE180, self._ALL)

        # Type de solitaire
        # Le mode avancé permet d'ajouter des billes spéciales
        # Dans les deux premiers modes avancés, on impose en outre que deux billes voisines horizontalement ou verticalement
        # ne peuvent être toutes les deux "spéciales"
        self._ADVANCED_1_MODE = "Mode avancé 1"  # Mode étendu incluant des billes marquées 2 ou 3
        self._ADVANCED_2_MODE = "Mode avancé 2"  # Mode étendu incluant des billes "marquées" H, V ou HV
        self._FULL_ADVANCED_MODE = "Mode avancé complet" # Mode étendu incluant toutes les billes spéciales
        self._NORMAL_MODE = "Mode normal"  # Mode classique de solitaire
        self._MODES = [self._NORMAL_MODE, self._ADVANCED_1_MODE, self._ADVANCED_2_MODE, self._FULL_ADVANCED_MODE]
        #
        # # Différentes configurations du plateau
        self._ENGLISH = "Anglaise"
        #  . . 0 0 0 . .
        #  . . 0 0 0 . .
        #  0 0 0 0 0 0 0
        #  0 0 0 _ 0 0 0
        #  0 0 0 0 0 0 0
        #  . . 0 0 0 . .
        #  . . 0 0 0 . .
        #  33 trous
        self._EUROPE = "Européenne"
        #  . . 0 0 0 . .
        #  . 0 0 0 0 0 .
        #  0 0 0 _ 0 0 0
        #  0 0 0 0 0 0 0
        #  0 0 0 0 0 0 0
        #  . 0 0 0 0 0 .
        #  . . 0 0 0 . .
        # 37 trous
        self._GERMAN = "Allemande"
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
        #  0 0 0 0 0 0 0 0 0
        #  0 0 0 0 _ 0 0 0 0
        #  0 0 0 0 0 0 0 0 0
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
        # 45 trous
        self._ASYMMETRIC = "Asymétrique"
        #  . . 0 0 0 . . .
        #  . . 0 0 0 . . .
        #  . . 0 0 0 . . .
        #  0 0 0 0 0 0 0 0
        #  0 0 0 _ 0 0 0 0
        #  0 0 0 0 0 0 0 0
        #  . . 0 0 0 . . .
        #  . . 0 0 0 . . .
        # 39 trous
        self._DIAMOND = "Diamant"
        #  . . . . 0 . . . .
        #  . . . 0 0 0 . . .
        #  . . 0 0 0 0 0 . .
        #  . 0 0 0 0 0 0 0 .
        #  0 0 0 0 _ 0 0 0 0
        #  . 0 0 0 0 0 0 0 .
        #  . . 0 0 0 0 0 . .
        #  . . . 0 0 0 . . .
        #  . . . . 0 . . . .
        # 41 trous
        # Ensemble des valeurs de configuration
        self._CONFIGURATIONS = (self._ENGLISH, self._EUROPE, self._GERMAN, self._ASYMMETRIC, self._DIAMOND)

        # Constantes pour coder les déplacements :
        self._SRC = "Couple bille, position à déplacer"
        self._DST = "Position finale de la bille à déplacer"
        self._RM_LST = "Liste des couples billes, positions à supprimer"
        #
        # Constantes pour le "Back-Tracking"
        self._MOVES_LIST = "Liste des 'meilleurs' déplacements"
        self._SCORE = "Score obtenu par la liste des déplacements"
        # # Utilisation de la constante const.BOARD pour le plateau
        # # const.BOARD = ...
        #

    # Constantes définissant l'état d'une bille
    # Remarque : Une bille ne peut avoir qu'une seule propriété à la fois.
    #            Pas de combinaison possible...
    @property
    def EMPTY(self) -> str:
        """
        Trou sans bille
        """
        return self._EMPTY

    @property
    def PEG(self) -> str:
        """
        Bille classique
        """
        return self._PEG

    @property
    def TWO(self) -> str:
        """
        Bille pouvant passer au-dessus de 2 autres billes/trous au maximum
        """
        return self._TWO

    @property
    def THREE(self) -> str:
        """
        Bille pouvant passer au-dessus de 3 autres billes/trous au maximum
        """
        return self._THREE

    @property
    def HORIZONTAL(self) -> str:
        """
        Bille supprimant ses deux voisines horizontales (si elles existent ) lorsqu'elle est supprimée
        L'opération est récursive si une de ces voisines possède aussi
        une propriété similaire
        OU
        Plateau symétrique selon l'axe horizontal
        """
        return self._HORIZONTAL

    @property
    def VERTICAL(self) -> str:
        """
        Bille supprimant ses deux voisines verticales (si elles existent ) lorsqu'elle est supprimée
        L'opération est récursive si une de ces voisines possède aussi
        une propriété similaire
        OU
        Plateau symétrique selon l'axe vertical
        """
        return self._VERTICAL

    @property
    def BOTH(self) -> str:
        """
        Bille ayant à la fois la propriété VERTICAL et HORIZONTAL
        """
        return self._BOTH

    @property
    def PROPERTIES(self) -> set[str]:
        """
        Ensemble des valeurs possibles pour la propriété d'une bille
        """
        return self._PROPERTIES

    @property
    def PROPERTY(self) -> str:
        """
        Clé du dictionnaire contenant la propriété de la bille
        """
        return self._PROPERTY

    # Clés du dictionnaire représentant une position
    @property
    def NLINE(self) -> str:
        """
        Clé du dictionnaire d'une position contenant le numéro de la ligne
        """
        return self._NLINE

    @property
    def NCOL(self) -> str:
        """
        Clé du dictionnaire d'une position contenant le numéro de la colonne
        """
        return self._NCOL

    @property
    def NAME(self) -> str:
        """
        Nom de la configuration du plateau
        """
        return self._NAME

    @property
    def BOARD(self) -> str:
        """
        Clé du dictionnaire représentant un plateau contenant la liste des listes de billes
        """
        return self._BOARD

    @property
    def CENTER(self) -> str:
        """
        Clé du dictionnaire représentant un plateau contenant la position de la bille à retirer
        """
        return self._CENTER

    @property
    def SYMMETRIES(self) -> str:
        """
        Clé du dictionnaire représentant un plateau contenant les symétries que présente le plateau
        """
        return self._SYMMETRIES

    # Axes de symétrie :
    @property
    def NONE(self) -> str:
        """
        Aucune symétrie
        """
        return self._NONE

    # Property HORIZONTAL : symétrie selon l'axe horizontal
    # Property VERTICAL : symétrie selon l'axe horizontal

    @property
    def DIRECT_DIAG(self) -> str:
        """
        Symétrie par rapport à la diagonale principale
        """
        return self._DIRECT_DIAG

    @property
    def INDIRECT_DIAG(self) -> str:
        """
        Symétrie par rapport à la diagonale secondaire
        """
        return self._INDIRECT_DIAG

    @property
    def DIRECT_ROTATE90(self) -> str:
        """
        Invariant par rotation de 90°
        """
        return self._DIRECT_ROTATE90

    @property
    def INDIRECT_ROTATE90(self) -> str:
        """
        Invariant par rotation de -90°
        """
        return self._INDIRECT_ROTATE90

    @property
    def ROTATION180(self) -> str:
        """
        Invariant par rotation de 180°
        """
        return self._ROTATE180

    @property
    def ALL(self) -> str:
        """
        Toutes les invariances (symétries et rotations)
        """
        return self._ALL

    @property
    def SYMMETRY_VALUES(self) -> tuple[None, str, str, str, str, str, str, str, str, str]:
        """
        Ensemble des valeurs possibles pour les symétries du plateau
        """
        return self._SYMMETRY_VALUES

    # 3 configurationds différentes du jeu
    @property
    def NORMAL_MODE(self) -> str:
        """
        Solitaire normal
        """
        return self._NORMAL_MODE

    @property
    def ADVANCED_1_MODE(self) -> str:
        """
        Solitaire incluant des billes spéciales pouvant passer par-dessus 2 ou 3 billes
        avec la restriction suivante :
        deux billes spéciales ne peuvent être voisines
        """
        return self._ADVANCED_1_MODE

    @property
    def ADVANCED_2_MODE(self) -> str:
        """
        Solitaire incluant des billes spéciales entraînant leurs voisines dans la suppression
        avec la restriction suivante :
        deux billes spéciales ne peuvent être voisines
        """
        return self._ADVANCED_2_MODE

    @property
    def FULL_ADVANCED_MODE(self) -> str:
        """
        Solitaire incluant des billes spéciales sans aucune restriction
        """
        return self._FULL_ADVANCED_MODE

    @property
    def MODES(self) -> list[str]:
        """
        Liste des modes de jeu (NORMAL_MODE, ADVANCED_MODE et FULL_ADVANCED_MODE)
        """
        return self._MODES

    # Différentes configurations du plateau
    @property
    def ENGLISH(self) -> str:
        """
        Configuration anglaise
        """
        return self._ENGLISH

    @property
    def EUROPE(self) -> str:
        """
        Configuration européenne
        """
        return self._EUROPE

    @property
    def GERMAN(self) -> str:
        """
        Configuration allemande
        """
        return self._GERMAN

    @property
    def ASYMMETRIC(self) -> str:
        """
        Configuration asymétrique
        """
        return self._ASYMMETRIC

    @property
    def DIAMOND(self) -> str:
        """
        Configuration en diamant
        """
        return self._DIAMOND

    @property
    def CONFIGURATIONS(self) -> tuple[str, str, str, str, str]:
        """
        Ensemble des configurations
        """
        return self._CONFIGURATIONS

    # Dictionnaire des déplacements
    @property
    def SRC(self) -> str:
        """
        Source du déplacement (bille, position)
        """
        return self._SRC

    @property
    def DST(self) -> str:
        """
        Position finale du déplacement
        """
        return self._DST

    @property
    def RM_LST(self) -> str:
        """
        Liste des couples billes, positions à supprimer
        """
        return self._RM_LST

    # Constantes pour la solution
    @property
    def MOVES_LIST(self) -> str:
        """
        Clé du dictionnaire contenant la liste des déplacements de la solution
        """
        return self._MOVES_LIST

    @property
    def SCORE(self) -> str:
        """
        Clé du dictionnaire contenant le score de la solution
        """
        return self._SCORE


# Instanciation des constantes
CONST = Consts()

