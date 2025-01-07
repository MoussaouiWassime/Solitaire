import pygame
from Model.Consts import CONST

# Partie chargement des images
# Récupération des images du fond, des billes et des vides/trous
# ==============================================================


class Images:
    # Image de fond de l'écran
    img_background = None
    # Liste des images pour les "billes" selon les propriétés des billes
    img_pegs = None
    # Dimension des "billes"
    w_pegs = 50
    h_pegs = 50
    # Dimension du "trou" (place sans bille)
    w_hole = 50
    h_hole = 40
    # !! La base du trou doit être alignée avec la base des billes
    # Répertoire où se trouvent les images
    sources = 'Images/'

    # Largeur de la fenêtre
    w_width = 1024
    # Hauteur de la fenêtre
    w_height = 1024

    img_hole_selected = None
    img_peg_selected = None

    # Image utilisée pour l'icône
    caption = None

    @staticmethod
    def load_images():
        """
        Chargement des images du jeu

        :return: Rien
        :rtype: None
        """
        # Chargement des images
        # ---------------------
        Images.img_background = pygame.image.load(Images.sources + 'fond.png')
        props = {
            CONST.PEG: ("peg.png", "peg-selected.png"),
            CONST.TWO: ("peg-2.png", "peg-2-selected.png"),
            CONST.THREE: ("peg-3.png", "peg-3-selected.png"),
            CONST.HORIZONTAL: ("peg-h.png", "peg-h-selected.png"),
            CONST.VERTICAL: ("peg-v.png", "peg-v-selected.png"),
            CONST.BOTH: ("peg-hv.png", "peg-hv-selected.png"),
            CONST.EMPTY: ("hole.png", "hole-selected.png"),
        }
        Images.img_pegs = {id: (pygame.image.load(Images.sources + img), pygame.image.load(Images.sources + img_selected))  for id, (img, img_selected) in props.items()}

        # Taille de la fenêtre
        Images.w_width, Images.w_height = Images.img_background.get_width(), Images.img_background.get_height()

        # Taille des billes
        Images.w_pegs, Images.h_pegs = Images.img_pegs[CONST.PEG][0].get_width(), Images.img_pegs[CONST.PEG][0].get_height()

        # Taille du trou sans bille
        Images.w_hole, Images.h_hole = Images.img_pegs[CONST.EMPTY][0].get_width(), Images.img_pegs[CONST.EMPTY][0].get_height()

        # Icône du jeu
        Images.caption = pygame.image.load(Images.sources + 'caption.png')

    @staticmethod
    def convert(screen: pygame.Surface) -> None:
        Images.img_background = Images.img_background.convert(screen)
        for key in Images.img_pegs:
            Images.img_pegs[key] = (Images.img_pegs[key][0].convert_alpha(screen), Images.img_pegs[key][1].convert_alpha(screen))

    @staticmethod
    def get_image(iid: str, selected: bool) -> pygame.Surface:
        """
        Récupération des images des billes ou du vide du jeu.

        :param iid: Identifiant du type de bille ou du vide (CONST.EMPTY)
        :type iid: str
        :param selected: Détermine l'image à retourner. True désigne l'image sélectionnée,
        False désigne l'image non sélectionnée.
        :type selected: bool
        :return: Image correspondante
        :rtype: pygame.Surface
        """
        return Images.img_pegs[iid][1 if selected else 0]

    @staticmethod
    def get_window_size() -> tuple:
        """
        Retourne la taille de la fenêtre principale.
        Il s'agit en fait des dimensions de l'image dessinée en fond d'écran.

        :return: (largeur, hauteur) de l'image
        :rtype: tuple[int, int]
        """
        return Images.w_width, Images.w_height

    @staticmethod
    def get_window_width() -> int:
        """
        Retourne la largeur de la fenêtre principale.
        Elle correspond à la largeur de l'image dessinée en fond d'écran.

        :return: Largeur de la fenêtre principale
        :rtype: int
        """
        return Images.w_width

    @staticmethod
    def get_window_height() -> int:
        """
        Retourne la hauteur de la fenêtre principale.
        Elle correspond à la hauteur de l'image dessinée en fond d'écran.

        :return: Hauteur de la fenêtre principale.
        :rtype: int
        """
        return Images.w_height

    @staticmethod
    def get_peg_width() -> int:
        """
        Retourne la largeur d'une bille.
        Elle correspond à la largeur de l'image représentant la bille.

        :return: Largeur d'une bille.
        :rtype: int
        """
        return Images.w_pegs

    @staticmethod
    def get_peg_height() -> int:
        """
        Retourne la hauteur d'une bille.
        Elle correspond à la hauteur de l'image représentant la bille.

        :return: Hauteur d'une bille.
        :rtype: int
        """
        return Images.h_pegs

    @staticmethod
    def get_hole_width() -> int:
        """
        Retourne la largeur d'un trou dans le jeu.
        Elle correspond à la largeur de l'image représentant un trou.

        :return: Largeur d'un trou dans le jeu.
        :rtype: int
        """
        return Images.w_hole

    @staticmethod
    def get_hole_height() -> int:
        """
        Retourne la hauteur d'un trou dans le jeu.
        Elle correspond à la hauteur de l'image représentant un trou.

        La hauteur d'un trou est plus petite que celle d'une bille. Il faut
        adapter l'affichage pour conserver l'alignement.

        :return: Hauteur du trou dans le jeu.
        :rtype: int
        """
        return Images.h_hole

