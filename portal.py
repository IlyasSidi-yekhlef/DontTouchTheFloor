import pygame #On importe le module Pygame

class Portal(pygame.sprite.Sprite): #On définit la classe Plateforme() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu  # On définit un attribut contenant les fonctions de la classe Jeu()
        self.pm = 2  # On définit un attribut contenant les points de mouvements (ou vélocité) du monstre
        self.image = pygame.image.load('composants/images/personnages/teleporteur.png')  # On définit un attribut contenant le sprite du monstre
        self.rect = self.image.get_rect()  # On définit un attribut contenant la position du monstre
        self.rect.x = 200  # On définit un attribut contenant les coordonnées d'apparition en X du monstre
        self.rect.y = 600  # On définit un attribut contenant les coordonnées d'apparition en Y du monstre
        self.image = pygame.transform.scale(self.image, (50, 70))  # On redimensionne le sprite de notre monstre
        self.image2 = pygame.image.load('composants/images/personnages/teleporteur2.png')
        self.rectb = self.image2.get_rect()  # On définit un attribut contenant la position de la barre de pv
        self.rectb.x = 10  # On définit un attribut contenant les coordonnées d'apparition en X de la barre de pv
        self.rectb.y = 10  # On définit un attribut contenant les coordonnées d'apparition en Y de la barre de pv
        self.image2 = pygame.transform.scale(self.image2, (45, 65))  # On redimensionne le sprite de notre monstre

    def supprimer_porte(self):  # On définit une fonction permettant de supprimer un monstre
        self.jeu.portal.remove(self)

    def teleportation(self,x,y):  # On définit une fonction permettant de faire avancer le monstre vers nous
        self.jeu.portals.rectb.x = x
        self.jeu.portals.rectb.y = y
        if self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0 :
            self.jeu.personnage.rect.x = x
            self.jeu.personnage.rect.y = y
            self.jeu.sound_manager.play_sound('teleport_sound2')