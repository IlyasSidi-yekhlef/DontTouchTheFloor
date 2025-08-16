import pygame #On importe le module Pygame

class Jumppad(pygame.sprite.Sprite): #On définit la classe Jumppad() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu,x,y,longueur,largeur,sens,image):
        super().__init__()
        self.jeu = jeu    #On définit un attribut contenant les fonctions de la classe Jeu()
        self.image = image #On définit un attribut contenant le sprite de notre jumppad
        self.rect = self.image.get_rect()       #On définit un attribut contenant la position de notre jumppad
        self.rect.x = x #On définit un attribut contenant les coordonnées d'apparition en X
        self.rect.y = y #On définit un attribut contenant les coordonnées d'apparition en Y
        self.longueur=longueur  #On définit la longueur du jumppad
        self.largeur=largeur        #On définit la largueur du jumppad
        self.img=pygame.transform.scale(self.image, (self.longueur, self.largeur))       #On resize la taille du sprite
        self.sens = sens         #On définit le sens du jumppad(autrement appeler downpad quand il va vers le bas


    def collision_jumppad(self):       #Meme fonctionnement que la platforme au niveau des detection de collision
        x = self.rect.x
        y = self.rect.y
        x_personnage = self.jeu.personnage.rect.x
        y_personnage = self.jeu.personnage.rect.y
        longueur = self.rect.width + x
        largeur = self.rect.height + y
        longueur_personnage = self.jeu.personnage.rect.x + self.jeu.personnage.rect.width
        largeur_personnage = self.jeu.personnage.rect.y + self.jeu.personnage.rect.height

        if y_personnage < largeur and y_personnage > y and longueur_personnage > x and longueur_personnage < x + 20:
            self.jeu.personnage.rect.x -= self.jeu.personnage.pm
            if self.sens == 1:
                self.jeu.personnage.velocite = self.jeu.personnage.velocite_in          #Si on a 1 en parametre, on a un jumppad, qui boost donc vers le haut
                self.jeu.personnage.masse = 1                                          #En cas de collision on renetialise le saut(il n'y a pas de réel boost de saut)
                self.jeu.jump = True
            elif self.sens == -1:                                 #Dans le sens inverse il faut mettre -1, on a donc un downpad et execute la fonction down dans personnage qui pousse vers le bas et fait passer le personnage a travers les collisions
                self.jeu.personnage.down()

        elif y_personnage < largeur and y_personnage > y and x_personnage > longueur - 20 and x_personnage < longueur:
            self.jeu.personnage.rect.x += self.jeu.personnage.pm
            if self.sens == 1:
                self.jeu.personnage.velocite = self.jeu.personnage.velocite_in
                self.jeu.personnage.masse = 1
                self.jeu.jump = True
            elif self.sens == -1:
                self.jeu.personnage.down()

        elif x_personnage > x - 22 and x_personnage < longueur - 18 and  largeur_personnage > y and  largeur_personnage < y + 35.5:
            self.jeu.personnage.rect.y -= 24
            if self.sens==1:
                self.jeu.personnage.velocite = self.jeu.personnage.velocite_in
                self.jeu.personnage.masse = 1
                self.jeu.jump = True
            elif self.sens==-1:
                self.jeu.personnage.down()
        #elif x_personnage > x and x_personnage < longueur and largeur_personnage+longueur_personnage > y and  largeur_personnage + longueur_personnage< y + 35.5:
            #self.jeu.personnage.rect.y -= 24
            #self.jeu.personnage.rect.y -= self.jeu.personnage.rect.height
        elif x_personnage > x - 22 and x_personnage < longueur - 18 and y_personnage < largeur and y_personnage > largeur - 5:
            self.jeu.personnage.reset_jump()
            self.jeu.jump = False
            if self.sens == -1:
                self.jeu.personnage.down()



    def rezize_jumppad(self):
        return self.img               #On définit une fonction pour resize le jumppad