import pygame #On importe le module Pygame

class Door(pygame.sprite.Sprite): #On définit la classe Plateforme() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu  # On définit un attribut contenant les fonctions de la classe Jeu()
        self.pm = 2  # On définit un attribut contenant les points de mouvements
        self.image = pygame.image.load('composants/images/personnages/lockeddoor.png')  # On définit un attribut contenant le sprite de la porte
        self.rect = self.image.get_rect()  # On définit un attribut contenant la position du monstre
        self.rect.x = 150  # On définit un attribut contenant les coordonnées d'apparition en X de la porte
        self.rect.y = 620  # On définit un attribut contenant les coordonnées d'apparition en Y de la porte
        self.image = pygame.transform.scale(self.image, (50, 70))  # On redimensionne le sprite de notre porte
        self.salle = 0 #On définit un attribut pour changer de salle

    def supprimer_porte(self):  # On définit une fonction permettant de supprimer un monstre
        self.jeu.door.remove(self)

    def changer_salle(self):
        self.jeu.doors.salle += 1               #On passe a la salle suivante
        self.jeu.personnage.havekey = False         #On dit que le personnage posséde une clef
        "self.jeu.done = False"                         #Tentative de rénetialisation de l'action a executer qu'une seule fois

    def ouvrir_porte(self,x,y):  # On définit une fonction permettant d'ouvrir la porte et avancé au prochain niveau
        if self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0 and self.jeu.personnage.havekey == True:
            self.changer_salle()
            self.jeu.personnage.rect.x = x
            self.jeu.personnage.rect.y = y                   #On teleporte le personnage a la position initiale d la salle
            "self.jeu.done = False"
            self.jeu.sound_manager.play_sound('door_sound')           #On joue le son de la porte