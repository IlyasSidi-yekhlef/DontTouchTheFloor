import pygame  # On importe le module Pygame
from pouvoirs import Pouvoir  # On importe la classe Pouvoir() du ficheir pouvoirs.py
from plateforme import Plateforme  # On importe la classe Plateforme() du ficheir plateforme.py
import animation_sprite  # On importe le fichier animation_sprite.py


class Personnage(
    animation_sprite.Animation_sprite):  # On définit la classe Personnage() avec comme argument la fonction des animations des sprites
    def __init__(self, jeu):
        super().__init__(
            'Player 0')  # On définit le nom du premier sprite de notre personnage en utilisant la super classe
        self.jeu = jeu  # On définit un attribut contenant les fonctions de la classe Jeu()
        self.pv = 100  # On définit un attribut contenant les points de vie du personnage
        self.max_pv = 100  # On définit un attribut contenant les points de vie maximum du personnage
        self.pa = 10  # On définit un attribut contenant les points d'attaque du personnage
        self.pm = 4  # On définit un attribut contenant les points de mouvements (ou vélocité) du personnage
        self.rect = self.image.get_rect()  # On définit un attribut contenant la position du personnage
        self.rect.x = 0  # On définit un attribut contenant les coordonnées d'apparition en X du personnage
        self.rect.y = 50  # On définit un attribut contenant les coordonnées d'apparition en Y du personnage
        self.pouvoirs = pygame.sprite.Group()  # On définit un attribut contenant le groupe de sprite des pouvoirs
        self.image = pygame.transform.scale(self.image, (30, 30))  # On redimensionne le sprite de notre personnage
        self.bar = pygame.image.load('composants/images/personnages/Lifebar 4.png')
        self.rectb = self.bar.get_rect()  # On définit un attribut contenant la position de la barre de pv
        self.rectb.x = 10   # On définit un attribut contenant les coordonnées d'apparition en X de la barre de pv
        self.rectb.y = 10   # On définit un attribut contenant les coordonnées d'apparition en Y de la barre de pv
        self.velocite = 10  # On définit la vélocité du saut de notre personnage
        self.velocite_in = 10  # On définit la vélocité de la chute de notre personnage
        self.masse = 1  # On définit un attribut contenant la masse du personnage
        self.cinetique = 0  # On définit un attribut contenant la valeur de l'energie cinetique du saut
        self.havekey = False # On définit un atribut permetant de savoir si le personnage posséde une clé ou non

    def modifier_pv(self,
                    degats):  # On définit une fonction permettant de mettre à jour les points de vie du personnage
        self.pv -= degats

    def deplacement_droite(self):  # On définit la fonction qui permet au personnage de se déplacer à droite
        if not self.jeu.collisions(self, self.jeu.monstres):  # Si le personnage n'est pas en collision avec un monstre
            self.rect.x += self.pm  # alors on le déplace vers la droite

    def deplacement_gauche(self):  # On définit la fonction qui permet au personnage de se déplacer à gauche
        if not self.jeu.collisions(self, self.jeu.monstres):  # Si le personnage n'est pas en collision avec un monstre
            self.rect.x -= self.pm  # alors on le déplace vers la droite

    def utiliser_pouvoir(self):  # On déffinit la fonction qui permet au personnage d'utiliser un pouvoir
        if len(self.pouvoirs.sprites()) == 0:  # Si il n'y a pas de pouvoir à l'écran
            self.pouvoirs.add(Pouvoir(self))  # alors on fait apparaitre un pouvoir
            self.jeu.sound_manager.play_sound('tir_sound')

    def animation_d(
            self):  # On définit la fonction animation_d qui contient l'animation droite du personnage qui se trouve dans animation_sprite.py
        self.animation_droite()

    def animation_g(
            self):  # On définit la fonction animation_d qui contient l'animation gauche du personnage qui se trouve dans animation_sprite.py
        self.animation_gauche()

    def animation_s_d(
            self):  # On définit la fonction animation_s_d qui contient l'animation du saut vers la droite du personnage qui se trouve dans animation_sprite.py
        self.animation_saut_droite()

    def animation_s_g(
            self):  # On définit la fonction animation_s_g qui contient l'animation du saut vers la gauche du personnage qui se trouve dans animation_sprite.py
        self.animation_saut_gauche()

    def animation_c_d(
            self):  # On définit la fonction animation_c_d qui contient l'animation de la chute vers la droite du personnage qui se trouve dans animation_sprite.py
        self.animation_chute_droite()

    def animation_c_g(
            self):  # On définit la fonction animation_c_g qui contient l'animation de la chute vers la gauches du personnage qui se trouve dans animation_sprite.py
        self.animation_chute_gauche()

    def reset_jump(self):
        self.velocite = self.velocite_in
        self.masse = 1

    def saut(self):  # On définit la fonction permettant au personnage de sauter
        self.cinetique = (1 / 2) * self.masse * (
                    self.velocite ** 2) * 0.6  # On définit la formule de l'énergie cinétique (le *0,6 permet de réduire la taille du saut)

        self.rect.y -= self.cinetique  # On applique cette force au personnage

        self.velocite -= 1  # On réduit sa vélocité ce qui réduit la distance parcouru petit a petit

        if self.velocite < 0:  # Lorsque que le personnage n'a plus de vélocité sa masse est négatif pour qu'il puisse retombé
            self.masse = -1

        if self.velocite == -(
                self.velocite_in + 1):  # lorsque sa vélocité est égal a sa vélocité initiale négatif (+ 1 car il faut exercer la force quand la vélocité est est égal a celle initial négatif)
            self.velocite = self.velocite_in  # on reset le saut et on remet le saut a False
            self.masse = 1
            self.jeu.jump = False
            self.rect.y += 5  # permet de corrgiger un décallage du au coordonnées qui ne prennent pas de chiffre a virgule

    def lifebar(self):
        if self.pv > 75:                                              # On définit 4 état de la barre de pv selon les points de vie du personnage (tout les 25 pv en moins)
            self.bar = pygame.image.load('composants/images/personnages/Lifebar 4.png')
        if self.pv > 50 and self.pv < 75:
            self.bar = pygame.image.load('composants/images/personnages/Lifebar 3.png')
        if self.pv > 25 and self.pv < 50:
            self.bar = pygame.image.load('composants/images/personnages/Lifebar 2.png')
        if self.pv > 1 and self.pv < 25:
            self.bar = pygame.image.load('composants/images/personnages/Lifebar 1.png')

    def down(self):
        for i in range(1,11):
            self.rect.y += 30/i        #On définit une fonction qui pousse le personnage vers le bas pour le down pad
