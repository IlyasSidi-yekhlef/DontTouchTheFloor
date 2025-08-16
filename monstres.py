import pygame, random #On importe le module Pygame et Random

class Monstre(pygame.sprite.Sprite): #On définit la classe Monstre() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu #On définit un attribut contenant les fonctions de la classe Jeu()
        self.pv = random.randint(200,300) #On définit un attribut contenant une valeur aléatoire représentant les points de vie du monstre
        self.max_pv = 300                    #On définit un attribut contenant les points de vie maximum du monstre
        self.pa = 3                               #On définit un attribut contenant les points d'attaque du monstre
        self.pm = 4             #On définit un attribut contenant les points de mouvements (ou vélocité) du monstre
        self.image = pygame.image.load('composants/images/personnages/Monster.png') #On définit un attribut contenant le sprite du monstre
        self.rect = self.image.get_rect()                                         #On définit un attribut contenant la position du monstre
        self.rect.x = 1000                                  #On définit un attribut contenant les coordonnées d'apparition en X du monstre
        self.rect.y = 670                                   #On définit un attribut contenant les coordonnées d'apparition en Y du monstre
        self.image = pygame.transform.scale(self.image, (30, 30))                             #On redimensionne le sprite de notre monstre
        self.distance = 0
        self.taille_deplacement = 20*self.pm

    def supprimer_monstre(self): #On définit une fonction permettant de supprimer un monstre 
        self.jeu.monstres.remove(self)

    def modifier_pv(self, degats): #On définit une fonction permettant de mettre à jour les points de vie du monstre
        self.pv -= degats

        if self.pv <= 0: #Si le monstre n'a plus de points de vie alors on supprime notre monstre via la fonction supprimer_monstre()
            self.supprimer_monstre()
            self.jeu.sound_manager.play_sound('mort_monstre')                  #On joue le son de la mort du monstre

    def mouvement_monstre(self):                              #On définit une fonction permettant de faire avancer le monstre vers nous  
       if not self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0: #Si le monstre n'est pas en collision avec nous et qu'il ne colle pas le bord gauche de l'écran
            if self.taille_deplacement == self.distance:                     #alors le monstre avance vers notre personnage
                self.pm = -self.pm
            if -self.taille_deplacement == self.distance:
                self.pm = -self.pm
            self.rect.x += self.pm
            self.distance += self.pm
       elif self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0 :
           self.jeu.personnage.modifier_pv(self.pa)                             #On reduit les pv de personnage en cas de collision










