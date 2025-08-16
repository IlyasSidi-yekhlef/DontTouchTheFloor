import pygame, animation_sprite #On importe le module Pygame ainsi que le fichier animation_sprite.py

class Pouvoir(animation_sprite.Animation_sprite): #On définit la classe Pouvoir() avec comme argument la fonction des animations des sprites
    
    def __init__(self, personnage):
        super().__init__('Pouvoir 0') #On définit le nom du premier sprite de notre pouvoir en utilisant la super classe
        self.pm = 10                  #On définit un attribut contenant les points de mouvements (ou vélocité) du pouvoir
        self.image = pygame.transform.scale(self.image, (5, 5))  # On redimensionne le sprite de notre pouvoir
        self.rect = self.image.get_rect()                       #On définit un attribut contenant la position du pouvoir
        self.rect.x = personnage.rect.x - 30 #On définit un attribut contenant les coordonnées d'apparition en X du pouvoir
        self.rect.y = personnage.rect.y - 30 #On définit un attribut contenant les coordonnées d'apparition en Y du pouvoir
        self.personnage = personnage              #On définit un attribut contenant les fonctions de la classe Personnage()

    def supprimer_pouvoir(self): #On définit la fonction permettant de supprimer le pouvoir
        self.personnage.pouvoirs.remove(self)

    def mouvement_pouvoir_droite(self): #On définit la fonction permettant de faire bouger notre pouvoir vers la droite
        self.rect.x += self.pm

        for monstre in self.personnage.jeu.collisions(self, self.personnage.jeu.monstres): #Si le pouvoir rentre en collision avec un monstre
            self.supprimer_pouvoir()                  #alors on supprime le sprite de notre pouvoir et on retire des points de vie au monstre
            monstre.modifier_pv(self.personnage.pa)
        for jumper in self.personnage.jeu.collisions(self, self.personnage.jeu.jumper): #Si le pouvoir rentre en collision avec un monstre
            self.supprimer_pouvoir()                  #alors on supprime le sprite de notre pouvoir et on retire des points de vie au monstre
            jumper.modifier_pv(self.personnage.pa)
        for zappi in self.personnage.jeu.collisions(self, self.personnage.jeu.zappis): #Si le pouvoir rentre en collision avec un monstre
            self.supprimer_pouvoir()                  #alors on supprime le sprite de notre pouvoir et on retire des points de vie au monstre
            zappi.modifier_pv(self.personnage.pa)

        if self.rect.x > 1080: #Si le pouvoir sort de l'écran du jeu
            self.supprimer_pouvoir() #alors on le supprime

    def mouvement_pouvoir_gauche(self): #On définit la fonction permettant de faire bouger notre pouvoir vers la gauche
        self.rect.x -= self.pm

        for monstre in self.personnage.jeu.collisions(self, self.personnage.jeu.monstres): #Si le pouvoir rentre en collision avec un monstre
            self.supprimer_pouvoir()                  #alors on supprime le sprite de notre pouvoir et on retire des points de vie au monstre
            monstre.modifier_pv(self.personnage.pa)
        for jumper in self.personnage.jeu.collisions(self, self.personnage.jeu.jumper): #Si le pouvoir rentre en collision avec un monstre
            self.supprimer_pouvoir()                  #alors on supprime le sprite de notre pouvoir et on retire des points de vie au monstre
            jumper.modifier_pv(self.personnage.pa)
        for zappi in self.personnage.jeu.collisions(self, self.personnage.jeu.zappis): #Si le pouvoir rentre en collision avec un monstre
            self.supprimer_pouvoir()                  #alors on supprime le sprite de notre pouvoir et on retire des points de vie au monstre
            zappi.modifier_pv(self.personnage.pa)

        if self.rect.x + self.rect.width < 0: #Si le pouvoir sort de l'écran du jeu
            self.supprimer_pouvoir() #alors on le supprime

    def animation_p(self): #On définit la fonction animation_p qui contient l'animation du pouvoir qui se trouve dans animation_sprite.py 
        self.animation_pouvoir()






        
    