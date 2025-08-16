import pygame #On importe le module Pygame

class Key(pygame.sprite.Sprite): #On définit la classe Plateforme() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu  # On définit un attribut contenant les fonctions de la classe Jeu()
        self.pm = 2  # On définit un attribut contenant les points de mouvements (ou vélocité) du monstre
        self.image = pygame.image.load('composants/images/personnages/Key.png')  # On définit un attribut contenant le sprite du monstre
        self.rect = self.image.get_rect()  # On définit un attribut contenant la position du monstre
        self.rect.x = 1000  # On définit un attribut contenant les coordonnées d'apparition en X du monstre
        self.rect.y = 670  # On définit un attribut contenant les coordonnées d'apparition en Y du monstre
        self.image = pygame.transform.scale(self.image, (20, 30))  # On redimensionne le sprite de notre monstre

    def supprimer_key(self):  # On définit une fonction permettant de supprimer un monstre
        self.jeu.key.remove(self)

    def prendre_key(self):  # On définit une fonction permettant de faire avancer le monstre vers nous
        if self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0:
            self.supprimer_key()
            self.jeu.personnage.havekey = True
            self.jeu.sound_manager.play_sound('key_sound')