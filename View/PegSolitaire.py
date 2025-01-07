import pygame
from View.Images import Images

# from View.Button import Button
# from View.Digit import Digit
# from View.DigitClock import DigitClock
from Controller.Controller import Controller
from random import randint, choice

from Model.Consts import CONST


USER_END_GAME = pygame.USEREVENT + 1


class PegSolitaire:
    """
    Position de l'image dans le tuple du dictionnaire d'images
    """
    _pos_img = 0
    """
    Position des coordonnées de l'image dans le tuple du dictionnaire d'images
    """
    _pos_coords = 1

    def __init__(self, controller: Controller):

        pygame.init()
        pygame.font.init()
        self.font_size = 20
        # Initialisation des fontes
        self.bold_fonte = pygame.font.SysFont('Arial', self.font_size, bold=True)
        self.fonte = pygame.font.SysFont('Times New Roman', self.font_size)
        # Marge sur les bords de la fenêtre
        self.bord = 10

        # Chargement des images
        Images.load_images()

        self.size = Images.get_window_size()
        self.screen = pygame.display.set_mode((self.size[0], self.size[1]))
        pygame.display.set_caption('Solitaire')
        pygame.display.set_icon(Images.caption)
        Images.convert(self.screen)

        # Fin du jeu
        # Not yet used !!!
        self.ended = False

        self.controller = Controller()
        self.controller.set_win(self)

        # Initialisation du plateau
        # Mise en page
        # Marge verticale entre les billes
        self.vertical_margins = 20
        # Marge horizontale entre les billes
        self.horizontal_margins = 20

        # Coordonnées du point supérieur gauche de la surface du tableau
        # sous le format (x, y)
        self.left_corner = None
        # Liste des abscisses des trous (indice = numéro de colonne)
        self.holes_x = None
        # Liste des ordonnées des trous (indice = numéro de ligne)
        self.holes_y = None
        # Liste des abscisses des billes (identique à celle des trous)
        self.pegs_x = None
        # Liste des ordonnées des billes (décalage vers le haut par rapport aux trous car
        #   l'image d'une bille a une hauteur plus grande que celle d'un trou)
        self.pegs_y = None

        # Création de la liste des coordonnées des trous correspondant au plateau
        # avec le format (ligne, colonne)
        self.holes_coords = []

        # Image de fond avec les lettres pour les lignes et les chiffres pour les colonnes
        self.img_background = None

        # Coordonnées (ligne, colonne) de la bille sélectionnée
        # Celle-ci sera affichée avec un décalage de (-self.y_selected) par rapport aux autres billes
        self.selected_coord = None
        self.y_selected = Images.get_peg_height() // 2     # Offset de déplacement vers le haut pour une bille sélectionnée

        # Indice du déplacement à afficher dans la liste self.moves_list
        self.id_move_to_print = 0
        # Liste des déplacements possibles:
        # Données :
        # - src : Pion à déplacer, (ligne_src, colonne_src) = coordonnées du pion à déplacer
        # - dst : (ligne_dst, colonne_dst) = coordonnées de l'emplacement de destination du pion à déplacer
        # - lst_coords_rm : Liste des coordonnées des pions à supprimer sous la forme :
        #       [(ligne_1, colonne_1), (ligne_2, colonne_2), ...]
        # Format de la liste des déplacements :
        # [((ligne_src, colonne_src), (ligne_dst, colonne_dst), lst_coords_rm), ...]
        self.moves_list = None
        # Déplacement à afficher sous la forme :
        # ((ligne_src, colonne_src), ligne_dst, colonne_dst, lst_coords_rm)
        self.move_to_display = None

        mode = self.display_message("            Choisir la configuration du plateau :                                                   ",
                                    CONST.CONFIGURATIONS)
        self.controller.initialise_boardgame(CONST.CONFIGURATIONS[mode])

        self.initialise_holes()
        self.initialise_background()

        self.extended_mode = CONST.MODES[self.display_message("             Choisissez le mode de jeu :                                                                             ",
                                                              CONST.MODES)]
        self.controller.set_extended_mode(self.extended_mode)

        self.retrieve_moves()
        self.do_refresh = True

    def initialise_holes(self) -> None:
        """
        Calcul des emplacements des trous et des billes
        Stockage des emplacements effectifs

        :return: Rien
        """
        self.compute_positions()
        self.initialise_holes_images()

    def compute_positions(self) -> None:
        # Récupérer les dimensions du plateau de jeu
        nl, nc = self.controller.get_board_dimensions()
        # Calcul de la taille du plateau
        board_width = nc * Images.get_peg_width() + (nc - 1) * self.horizontal_margins
        if board_width > Images.get_window_width():
            raise RuntimeError("Les images dépassent la taille de la fenêtre en largeur. Il faudrait les redimensionner --> Not yet implemented !")
        board_height = nl * Images.get_peg_height() + (nl - 1) * self.vertical_margins
        if board_height > Images.get_window_height():
            raise RuntimeError("Les images dépassent la taille de la fenêtre en hauteur. Il faudrait les redimensionner --> Not yet implemented !")
        self.left_corner = ((Images.get_window_width() - board_width) // 2, (Images.get_window_height() - board_height) // 2)
        # Calcul des positions des trous
        self.pegs_x = []
        self.pegs_y = []
        self.holes_y = []

        y = self.left_corner[1]
        peg_height = Images.get_peg_height()
        hole_height = Images.get_hole_height()
        for i in range(nl):
            self.pegs_y.append(y)
            self.holes_y.append(y + peg_height - hole_height)
            y += peg_height + self.vertical_margins

        x = self.left_corner[0]
        peg_width = Images.get_peg_width()
        for j in range(nc):
            self.pegs_x.append(x)
            x += peg_width + self.horizontal_margins
        self.holes_x = self.pegs_x

    def initialise_background(self):
        # On duplique l'image de fond
        self.img_background = Images.img_background.copy()

        # On détermine la taille du texte pour le centrer
        w_text_line, h_text_line = self.fonte.size("M")
        w_text_column, h_text_column = self.fonte.size("00")

        w_peg, h_peg = self.pegs_x[1] - self.pegs_x[0], self.pegs_y[1] - self.pegs_y[0]

        black = pygame.Color(0, 0, 0)

        # Affichage du texte
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        x1 = self.pegs_x[0] - self.bord - w_text_line
        x2 = self.pegs_x[-1] + w_peg + self.bord
        # On centre sur la hauteur du texte
        y = (h_peg - h_text_line) // 2
        if y < 0:
            y = 0
        # Affichage des lettres (numéros de ligne)
        for li in range(len(self.pegs_y)):
            surf = self.fonte.render(letters[li], True, black)
            self.img_background.blit(surf, (x1, self.pegs_y[li] + y))
            self.img_background.blit(surf, (x2, self.pegs_y[li] + y))

        # Affichage des chiffres (numéros de colonne)
        y1 = self.pegs_y[-1] + h_peg + self.bord
        y2 = self.pegs_y[0] - 3*self.bord
        # Centrage sur la largeur
        x = (w_peg - w_text_column) // 2
        if x < 0:
            x = 0
        for co in range(len(self.pegs_x)):
            surf = self.fonte.render(str(co + 1), True, black)
            self.img_background.blit(surf, (self.pegs_x[co] + x, y1))
            self.img_background.blit(surf, (self.pegs_x[co] + x, y2))

    def pixel_to_board_coordinates(self, pixels: tuple[int, int]) -> tuple[int, int] | None:
        x, y = pixels
        if x < self.left_corner[0] or y < self.left_corner[1]:
            return None
        x -= self.left_corner[0]
        y -= self.left_corner[1]
        nl, nc = self.controller.get_board_dimensions()
        if x > nc*Images.get_peg_width() + (nl-1)*self.horizontal_margins or y > nl*Images.get_peg_height() + (nl-1)*self.vertical_margins:
            return None
        w, h = Images.get_peg_width() + self.horizontal_margins, Images.get_peg_height() + self.vertical_margins
        line, column = y // h, x // w
        if y > line*h + Images.get_peg_height() or x > column*w + Images.get_peg_width():
            return None
        if (line, column) not in self.holes_coords:
            # Aucun objet à cette position
            return None
        return line, column

    def initialise_holes_images(self) -> None:
        nl, nc = self.controller.get_board_dimensions()
        for li in range(nl):
            for co in range(nc):
                peg_property = self.controller.get_property((li, co))
                if peg_property is not None:
                    self.holes_coords.append((li, co))
        return None

    def retrieve_moves(self) -> None:
        self.moves_list = self.controller.get_moves()
        self.id_move_to_print = 0
        self.move_to_display = None
        if self.moves_list is not None and len(self.moves_list) == 0:
            # On crée un événement pour afficher dans ? secondes le message
            # "La partie est finie"
            pygame.time.set_timer(USER_END_GAME, 1500, 1)
        return None

    def select(self, coord: tuple[int, int] | None) -> None:
        """
        Cette méthode tente de sélectionner ou déselectionner la bille placée en position coord

        :param coord: Position du pion à sélectionner/déselectionner ou None
        """
        if coord is None or self.controller.is_empty(coord):
            # L'utilisateur a cliqué en dehors d'une bille
            if self.selected_coord:
                self.selected_coord = None
                self.set_refresh()
        # Sinon
        else:
            if coord != self.selected_coord:
                # L'utilisateur a sélectionné un autre pion
                self.selected_coord = coord
            else:
                # L'utilisateur a cliqué sur le pion sélectionné : on déselectionne la bille
                self.selected_coord = None
            self.set_refresh()

    def play(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if self.ended:
                        continue
                    # print(f"Keydown: {event.key}  - {pygame.K_LEFT}, {pygame.K_RIGHT}, {pygame.K_SPACE}")
                    elif event.key == pygame.K_h:
                        if self.moves_list is not None and len(self.moves_list) > 0:
                            self.move_to_display = self.moves_list[self.id_move_to_print]
                            self.id_move_to_print = (self.id_move_to_print + 1) % len(self.moves_list)
                            self.selected_coord = None
                            self.set_refresh()
                    elif event.key == pygame.K_u:
                        if self.controller.undo_move():
                            self.selected_coord = None
                            self.retrieve_moves()
                            self.set_refresh()
                    elif event.key == pygame.K_s:
                        self.display_message(f"Score : {self.controller.get_score()}")
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # Avant toute opération, on supprime l'affichage éventuel d'un déplacement possible
                    if self.move_to_display is not None:
                        self.move_to_display = None
                        self.set_refresh()
                    pos = event.pos
                    position = self.pixel_to_board_coordinates(pos)
                    # print(f"clic en {pos} - Coordonnées correspondantes du plateau : {position}")
                    # print("Position vide ? : ", self.controller.is_empty(position) if position is not None else "None")
                    # On regarde si c'est une demande de déplacement
                    # Pour cela, une bille doit être sélectionnée et la position doit correspondre à un vide
                    if position is not None and self.selected_coord is not None\
                            and self.controller.is_empty(position) \
                            and self.controller.apply_move(self.selected_coord, position):
                        self.retrieve_moves()
                        self.set_refresh()
                    else:
                        self.select(position)
                elif event.type == USER_END_GAME:
                    # La partie est finie
                    self.display_message(f"La partie est finie. Score = {self.controller.get_score()}")
                    # On stoppe le timer
                    pygame.time.set_timer(USER_END_GAME, 0)
            if self.do_refresh:
                self.refresh()

    def set_refresh(self, b: bool = True):
        self.do_refresh = b

    def refresh(self):
        # Dessin de l'image de fond
        if self.img_background is not None:
            self.screen.blit(self.img_background, (0, 0))
        else:
            self.screen.blit(Images.img_background, (0, 0))

        src_coord = None
        dst_coord = None
        lst_coord_rm = []
        # Affichage d'un mouvement
        if self.move_to_display is not None:
            src_coord, dst_coord, lst_coord_rm = self.move_to_display

        # Dessin des trous
        img = Images.get_image(CONST.EMPTY, False)
        img_selected = Images.get_image(CONST.EMPTY, True)
        for coord in self.holes_coords:
            pixel = self.holes_x[coord[1]], self.holes_y[coord[0]]
            _img = img_selected if coord == dst_coord else img
            self.screen.blit(_img, pixel)

        # print("Dessiner les billes : ", self.peg_img_dict.values())
        # Dessin des billes
        for coord in self.holes_coords:
            prop = self.controller.get_property(coord)
            if prop == CONST.EMPTY: # Il n'y a pas de bille à cette position
                continue
            pixel = [self.pegs_x[coord[1]], self.pegs_y[coord[0]]]
            img = Images.get_image(prop, coord == src_coord)
            alpha = False
            if coord in lst_coord_rm:
                alpha = True
                img.set_alpha(160)
            if coord == self.selected_coord:
                pixel[1] -= self.y_selected
            # print(f"Dessin d'une bille en {coord}")
            self.screen.blit(img, pixel)
            if alpha:
                img.set_alpha(255)

        self.do_refresh = False

        pygame.display.flip()

    def display_message(self, message: str, boutons: list[str] = ["Ok"]) -> int:
        """
        Affiche une boîte de dialogue et retourne le numéro de bouton (commençant à 0) cliqué

        :param message: Message de la boîte de dialogue
        :param boutons: Liste des boutons (chaînes de caractères)
        :return: Numéro du bouton cliqué
        """

        # Largeur maximale de la boîte de dialogue : 4/5 de la largeur de la fenêtre
        w_max = 3*self.size[0]//4
        # Premier rendu du message
        txt = self.bold_fonte.render(message, True, (0, 0, 0))
        message_list = [txt]
        if txt.get_width() > w_max:
            # Il faut découper le message !
            # Nombre de caractères :
            nb = (w_max * len(message)) // txt.get_width()
            txt = None
            # Découpe du message
            msgs = message.split(' ')
            # Construction des découpes
            s = ""
            message_list = []
            for m in msgs:
                if len(s) + len(m) <= nb:
                    s = m if len(s) == 0 else s + " " + m
                else:
                    message_list.append(self.bold_fonte.render(s, True, (0, 0, 0)))
                    s = m
            if s is not None:
                message_list.append(self.bold_fonte.render(s, True, (0, 0, 0)))
        # Calcul de la largeur max des textes
        w_t = max([m.get_width() for m in message_list]) + 2*self.bord
        # Création des boutons
        btns = []
        for s in boutons:
            btns.append(self.bold_fonte.render(s, True, (0, 0, 0)))
        # Calcul de la largeur totale des boîtes des boutons
        w = sum([s.get_width() + 2*self.bord for s in btns]) + self.bord*len(btns)
        # print("w =", w, "w_max =", w_max)
        bouton_list = []
        if w > w_max:
            # Il faut découper les boutons sur plusieurs lignes
            w = 0
            lst = []
            for btn in btns:
                _w = btn.get_width() + 3*self.bord
                if w + _w < w_max:
                    lst.append(btn)
                    w += _w
                else:
                    bouton_list.append(lst)
                    w = _w
                    lst = [btn]
            bouton_list.append(lst)
        else:
            bouton_list.append(btns)
        # print("len(bouton_list) =", len(bouton_list))
        # Calcul de la largeur max des boutons
        w_b = max([sum([b.get_width() for b in lst]) + self.bord*(len(lst)+1) for lst in bouton_list])
        # Largeur de la boîte de dialogue
        w_boite = max(w_t, w_b)
        # Calcul de la hauteur de la boîte de dialogue
        h_boite = len(message_list)*self.font_size + (len(message_list)+1)*self.bord + \
            len(bouton_list)*(self.font_size + 3*self.bord) + self.bord
        # On peut maintenant dessiner la boîte de dialogue
        x_boite = (self.size[0] - w_boite) // 2
        y_boite = (self.size[1] - h_boite) // 2
        # Dessin du fond de la boîte
        self.screen.fill((255, 255, 255), (x_boite, y_boite, w_boite, h_boite))
        # Dessin du cadre de la boîte
        pygame.draw.rect(self.screen, (0, 0, 0), (x_boite, y_boite, w_boite, h_boite), 1)
        # Affichage du texte
        y = y_boite + self.bord
        for m in message_list:
            self.screen.blit(m, (x_boite + (w_boite - m.get_width())//2, y))
            y += self.font_size + self.bord
        # Affichage des boutons
        # On construit en même temps les cadres des boutons
        y += self.bord
        btn_cadre = []
        for lst in bouton_list:
            w = sum([btn.get_width() for btn in lst]) + 3*len(lst)*self.bord
            space = (w_boite - w) // 2
            x = space + x_boite
            for btn in lst:
                # Calcul de la largeur du bouton
                w = btn.get_width() + 2*self.bord
                # Calcul de la hauteur du bouton
                h = self.font_size+ 2*self.bord
                # Stockage du cadre et du "texte" du bouton
                btn_cadre.append((x, y, x+w, y+h, btn))
                # Dessin du bouton
                self._display_button(btn_cadre[-1])
                x += w + self.bord
            y += 3*self.bord + self.font_size
        # Mise a jour de la fenêtre
        pygame.display.flip()
        # On attend que l'utilisateur clique sur un bouton...
        # On empêche la sortie de l'application ?...
        clicked_btn = -1
        # Animation du bouton lorsque la souris est dessus
        over_btn = -1
        while clicked_btn == -1:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                elif event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.MOUSEMOTION:
                    (x, y) = event.pos
                    # On recherche si la position se trouve sur un des boutons
                    over = -1
                    for (n, (x1, y1, x2, y2, _)) in enumerate(btn_cadre):
                        if x1 <= x <= x2 and y1 <= y <= y2:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                clicked_btn = n
                            else:
                                over = n
                    if event.type == pygame.MOUSEMOTION:
                        # On regarde s'il faut redessiner le bouton
                        refresh = False
                        if over != over_btn:
                            if over_btn != -1:
                                # On remet le bouton dans son état normal
                                self._display_button(btn_cadre[over_btn])
                                refresh = True
                            over_btn = over
                            if over_btn != -1:
                                # On active le nouveau bouton
                                self._display_button(btn_cadre[over_btn], actif=True)
                                refresh = True
                        if refresh:
                            pygame.display.flip()
        # On efface la boîte de dialogue
        self.refresh()
        return clicked_btn

    def _display_button(self, cadre: tuple, actif: bool = False, actualise: bool = False):
        """
        Usage interne uniquement : Dessine un bouton avec son texte

        :param cadre: tuple (x1, y1, x2, y2, btn) définissant le cadre du bouton (pt sup gauche, pt inf droit) et le
        contenu (btn) de type pygame.Surface
        :param actif: True si la souris est au-dessus du bouton
        :param actualise: True s'il faut rafraîchir la fenêtre immédiatement
        :return: Rien
        """
        # Récupération du cadre et du contenu
        (x1, y1, x2, y2, btn) = cadre
        w = x2 - x1
        h = y2 - y1
        # Dessin du fond du bouton
        col = (134, 255, 13) if actif else (192, 192, 192)
        self.screen.fill(col, (x1, y1, w, h))
        # Dessin du cadre
        pygame.draw.rect(self.screen, (0, 0, 0), (x1, y1, w, h), 2 if actif else 1)
        # Dessin du texte
        self.screen.blit(btn, (x1 + self.bord, y1 + self.bord))
        if actualise:
            pygame.display.flip()

