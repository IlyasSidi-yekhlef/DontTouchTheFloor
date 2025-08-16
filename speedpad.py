import pygame #On importe le module Pygame

class SpeedPad(pygame.sprite.Sprite): #On définit la classe SpeedPad() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu,x,y,longueur,largeur,image, vitesse):
        super().__init__()
        self.jeu = jeu    #On définit un attribut contenant les fonctions de la classe Jeu()
        self.image = image #On définit un attribut contenant le sprite de notre speedpad
        self.rect = self.image.get_rect()       #On définit un attribut contenant la position de notre speedpad(ou tapis roulant)
        self.rect.x = x #On définit un attribut contenant les coordonnées d'apparition en X
        self.rect.y = y #On définit un attribut contenant les coordonnées d'apparition en Y
        self.longueur=longueur                #On recupere la longueur du speedpad
        self.largeur=largeur             #On recupere la largueur du speedpad
        self.img=pygame.transform.scale(self.image, (self.longueur, self.largeur))  #On resize l'image
        self.vitesse = vitesse        #On prend la vitesse donné en parametre ,si elle est positif, le joueur est pousser a droite sinon a gauche quand negatif


    def collision(self):
        x = self.rect.x
        y = self.rect.y
        x_personnage = self.jeu.personnage.rect.x
        y_personnage = self.jeu.personnage.rect.y
        longueur = self.rect.width + x
        largeur = self.rect.height + y
        longueur_personnage = self.jeu.personnage.rect.x + self.jeu.personnage.rect.width
        largeur_personnage = self.jeu.personnage.rect.y + self.jeu.personnage.rect.height

        #La detection des collision fonctionne comme les platforme hors la collision elle meme

        if y_personnage < largeur and y_personnage > y and longueur_personnage > x and longueur_personnage < x + 20:
            self.jeu.personnage.rect.x -= self.jeu.personnage.pm

        elif y_personnage < largeur and y_personnage > y and x_personnage > longueur - 20 and x_personnage < longueur:
            self.jeu.personnage.rect.x += self.jeu.personnage.pm

        elif x_personnage > x - 22 and x_personnage < longueur -18 and  largeur_personnage > y and  largeur_personnage < y + 35.5:
            self.jeu.personnage.rect.y -= 24
            self.jeu.personnage.rect.x += self.vitesse            #On pousse le personnage en lui rajoutent la vitesse mis en parametre a sa positon x

        elif x_personnage > x - 22 and x_personnage < longueur - 18 and y_personnage < largeur and y_personnage > largeur - 20:
            self.jeu.personnage.reset_jump()
            self.jeu.jump = False





    def rezize(self):
        return self.img        #On définit une fonction pour resize le speedpad
