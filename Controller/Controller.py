from random import randint
from Model.Consts import CONST
from Model.Plateau import *
from Model.Bille import *
from Model.Position import *
from Model.Jeu import *


def __construireJeu(config: str) -> list[list[dict]] | None:
    print("Fonction construireJeu manquante !")
    return None


def __getPlateauJeu(jeu: dict) -> list[list[dict]] | None:
    print("Fonction getPlateauJeu manquante !")
    return None


def __getDimensionsPlateau(plateau: list[list[dict]]) -> tuple[int, int] | None:
    print("Fonction getDimensionsPlateau manquante !")
    return None


def __getPropertyPlateau(plateau: list[list[dict]], position: dict) -> str | None:
    print("Fonction getPropertyPlateau manquante !")
    return None


def __isPositionVidePlateau(plateau: list[list[dict]], position: dict) -> bool:
    print("Fonction isPositionVidePlateau manquante !")
    return False


def __getDeplacementPlateau(plateau: list[list[dict]], src: dict, dst: dict) -> dict | None:
    print("Fonction getDeplacementPlateau manquante !")
    return None


def __appliquerDeplacementPlateau(plateau: list[list[dict]], dep: dict) -> None:
    print("Fonction appliquerDeplacementPlateau manquante !")
    return None


def __chercherDeplacementsPlateau(plateau: list[list[dict]]) -> list[dict] | None:
    print("Fonction chercherDeplacementsPlateau manquante !")
    return None


def __getSourcePositionDeplacement(dep: dict) -> dict | None:
    print("Fonction getSourcePositionDeplacement manquante !")
    return None


def __getDestinationPositionDeplacement(dep: dict) -> dict | None:
    print("Fonction getDestinationPositionDeplacement manquante !")
    return None


def __getListePositionsASupprimerDeplacement(dep: dict) -> list[dict] | None:
    print("Fonction getListePositionsASupprimerDeplacement manquante !")
    return None


def __annulerDeplacementPlateau(plateau: list[list[dict]], dep: dict) -> None:
    print("Fonction annulerDeplacementPlateau manquante !")
    return None


def __getScoreJeu(jeu: dict) -> int:
    print("Fonction getScoreJeu manquante !")
    return -1


def __setModeAvancePlateau(plateau: list[list[dict]], mode: str, p: float) -> None:
    print("Fonction setModeAvancePlateau manquante !")
    return None


def load_function(name: str) -> callable:
    if name in globals():
        return globals()[name]
    name = '__' + name
    if name not in globals():
        print(f"Implementation Error : {name} not defined")
        raise ModuleNotFoundError(name)
    return globals()[name]


class Controller:

    def __init__(self):
        self.win = None

        # Récupération des méthodes existantes
        # et remplacement par des méthodes par défaut si non existantes
        self.construireJeu = load_function("construireJeu")
        self.getPlateauJeu = load_function("getPlateauJeu")
        self.getDimensionsPlateau = load_function("getDimensionsPlateau")
        self.getPropertyPlateau = load_function("getPropertyPlateau")
        self.isPositionVidePlateau = load_function("isPositionVidePlateau")
        self.getDeplacementPlateau = load_function("getDeplacementPlateau")
        self.appliquerDeplacementPlateau = load_function("appliquerDeplacementPlateau")
        self.chercherDeplacementsPlateau = load_function("chercherDeplacementsPlateau")
        self.getSourcePositionDeplacement = load_function("getSourcePositionDeplacement")
        self.getDestinationPositionDeplacement = load_function("getDestinationPositionDeplacement")
        self.getListePositionsASupprimerDeplacement = load_function("getListePositionsASupprimerDeplacement")
        self.annulerDeplacementPlateau = load_function("annulerDeplacementPlateau")
        self.getScoreJeu = load_function("getScoreJeu")
        self.setModeAvancePlateau = load_function("setModeAvancePlateau")

        self.jeu = None
        self.plateau = None
        self.moves_list = []

    def initialise_boardgame(self, config: str) -> None:
        """
        Initialise le plateau de jeu en fonction de la configuration passée en paramètre

        :param config: une chaîne de caractères parmi la liste de la constante CONST.CONFIGURATION
        :return: Rien
        :raise ValueError: Si la configuration n'est pas reconnue
        """
        if config not in CONST.CONFIGURATIONS:
            raise ValueError("La configuration n'est pas reconnue")

        self.jeu = self.construireJeu(config)
        self.plateau = self.getPlateauJeu(self.jeu)

    @staticmethod
    def position_to_tuple(position: dict) -> tuple[int, int]:
        return position[CONST.NLINE], position[CONST.NCOL]

    @staticmethod
    def tuple_to_position(t: tuple[int, int]) -> dict:
        return {CONST.NLINE: t[0], CONST.NCOL: t[1]}

    def get_board_dimensions(self) -> tuple[int, int]:
        """
        Retourne les dimensions (lignes, colonnes) du plateau de jeu.

        :return: Dimensions du plateau de jeu
        :raise RuntimeError: Si le plateau n'est pas défini.
        """
        if self.plateau is None:
            raise RuntimeError("Le plateau n'est pas initialisé !")
        return self.getDimensionsPlateau(self.plateau)

    def get_property(self, pos: tuple[int, int]) -> str | None:
        try:
            return self.getPropertyPlateau(self.plateau, Controller.tuple_to_position(pos))
        except ValueError:
            return None

    def set_win(self, win: object) -> None:
        self.win = win
        return None

    def is_empty(self, pos: tuple[int, int]) -> bool:
        """
        Détermine si la position est vide ou non.

        :param pos: Position (ligne, colonne)
        :return: True si la position est vide, False sinon
        """
        return self.isPositionVidePlateau(self.plateau, Controller.tuple_to_position(pos))

    def apply_move(self, src_pos: tuple[int, int], dst_pos: tuple[int, int]) -> bool:
        dep = self.getDeplacementPlateau(self.plateau, Controller.tuple_to_position(src_pos), self.tuple_to_position(dst_pos))
        res = False
        if dep is not None:
            self.appliquerDeplacementPlateau(self.plateau, dep)
            self.moves_list.append(dep)
            res = True
        return res

    def get_moves(self) -> list[tuple[tuple[int, int], tuple[int, int], list[tuple[int, int]]]] | None:
        _lst = self.chercherDeplacementsPlateau(self.plateau)
        if _lst is None:
            return None
        return [(
            Controller.position_to_tuple(self.getSourcePositionDeplacement(dep)),
            Controller.position_to_tuple(self.getDestinationPositionDeplacement(dep)),
            [Controller.position_to_tuple(pos) for pos in self.getListePositionsASupprimerDeplacement(dep)]
        )for dep in _lst]

    def undo_move(self) -> bool:
        if len(self.moves_list) > 0:
            self.annulerDeplacementPlateau(self.plateau, self.moves_list.pop())
            return True
        return False

    def get_score(self) -> int:
        return self.getScoreJeu(self.jeu)

    def set_extended_mode(self, mode: str) -> None:
        self.setModeAvancePlateau(self.plateau, mode, 0.5)
