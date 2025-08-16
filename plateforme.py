import pygame #On importe le module Pygame

class Plateforme(pygame.sprite.Sprite): #On définit la classe Plateforme() avec comme argument la fonction des animations des sprites
    #création de la classe plateforme
    def __init__(self, jeu,x,y,longueur,largeur,image):
        super().__init__()
        self.jeu = jeu    #On définit un attribut contenant les fonctions de la classe Jeu()
        self.image = image #On définit un attribut contenant le sprite de notre plateforme
        self.rect = self.image.get_rect()       #On définit un attribut contenant la position de notre plateforme
        self.rect.x = x #On définit un attribut contenant les coordonnées d'apparition en X de notre plateforme
        self.rect.y = y #On définit un attribut contenant les coordonnées d'apparition en Y de notre plateforme
        self.longueur=longueur #On définit un attribut contenant les coordonnées d'apparition en longueur de notre plateforme
        self.largeur=largeur  #On définit un attribut contenant les coordonnées d'apparition en largeur de notre plateforme
        self.img=pygame.transform.scale(self.image, (self.longueur, self.largeur))# permet de modifier l'image en paramètre avec les paramètre longueur et largeur

    #fonction permettent les collision des plateforme
    def collision(self):
        x = self.rect.x # parramètre X de la plateforme
        y = self.rect.y # parramètre Y de la plateforme
        x_personnage = self.jeu.personnage.rect.x  # on récupère le X du personnage
        y_personnage = self.jeu.personnage.rect.y  # on récupère le Y du personnage
        longueur = self.rect.width + x  # on définit la longueur de la plateforme
        largeur = self.rect.height + y  # on définit la largeurde la plateforme
        longueur_personnage = self.jeu.personnage.rect.x + self.jeu.personnage.rect.width  # on définit la longueur du personnage
        largeur_personnage = self.jeu.personnage.rect.y + self.jeu.personnage.rect.height  # on définit la largeur du personnage
        if y_personnage < largeur and y_personnage > y and longueur_personnage > x and longueur_personnage < x + 20:
            self.jeu.personnage.rect.x -= self.jeu.personnage.pm # ici on regarde si le personnage le personnage est dans la zone de collision droite de la plateforme

        elif y_personnage < largeur and y_personnage > y and x_personnage > longueur - 20 and x_personnage < longueur:
            self.jeu.personnage.rect.x += self.jeu.personnage.pm # ici on regarde si le personnage le personnage est dans la zone de collision gauche de la plateforme


        elif x_personnage > x - 22 and x_personnage < longueur - 18 and  largeur_personnage > y - 1 and  largeur_personnage < y + 35:
            self.jeu.personnage.rect.y -= 24 # ici on regarde si le personnage le personnage est dans la zone de collision du haut de la plateforme

        elif x_personnage > x - 22 and x_personnage < longueur - 18 and y_personnage < largeur and y_personnage > largeur - 20:
            self.jeu.personnage.reset_jump()
            self.jeu.jump = False # ici on regarde si le personnage le personnage est dans la zone de collision du bas  de la plateforme


    def rezize(self): # permet de resize l'image pour les niveauc
        return self.img