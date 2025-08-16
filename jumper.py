import pygame, random #On importe le module Pygame et Random

class Jumper(pygame.sprite.Sprite): #On définit la classe Jumper() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu #On définit un attribut contenant les fonctions de la classe Jeu()
        self.pv = random.randint(100,150) #On définit un attribut contenant une valeur aléatoire représentant les points de vie
        self.max_pv = 300                    #On définit un attribut contenant les points de vie maximum
        self.pa = 3                               #On définit un attribut contenant les points d'attaque
        self.pm = 3             #On définit un attribut contenant les points de mouvements
        self.cinetique = 0
        self.velocite_in = random.randint(5, 8)  #On géner une taille de saut aléatoire
        self.velocite = self.velocite_in
        self.masse = 1
        self.image = pygame.image.load('composants/images/personnages/Jumper.png') #On définit un attribut contenant le sprite du jumper
        self.rect = self.image.get_rect()                                         #On définit un attribut contenant la position du jumper
        self.rect.x = 1000                                  #On définit un attribut contenant les coordonnées d'apparition en X
        self.rect.y = 500                                   #On définit un attribut contenant les coordonnées d'apparition en Y
        self.image = pygame.transform.scale(self.image, (30, 30))                             #On redimensionne le sprite de notre jumper
        self.distance = 0                  #On définit une variable pour la distance
        self.taille_deplacement = 20 * self.pm

    def randomjump(self):
        self.velocite_in =  random.randint(5, 8)
        self.velocite = self.velocite_in

    def supprimer_jumper(self): #On définit une fonction permettant de supprimer un jumper
        self.jeu.jumper.remove(self)

    def modifier_pv(self, degats): #On définit une fonction permettant de mettre à jour les points de vie du jumper
        self.pv -= degats

        if self.pv <= 0: #Si le monstre n'a plus de points de vie alors on supprime notre monstre via la fonction supprimer_jumper()
            self.supprimer_jumper()
            self.jeu.sound_manager.play_sound('jumperdeath')          #On joue le son de la mort d'un jumper

    def mouvement_jumper(self):                              #On définit une fonction permettant de faire avancer le jumper vers nous
       if not self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0: #Si le jumper n'est pas en collision avec nous et qu'il ne colle pas le bord gauche de l'écran
            if self.taille_deplacement == self.distance:  # alors le jumper avance vers notre personnage
                self.pm = -self.pm
            if -self.taille_deplacement == self.distance:
                self.pm = -self.pm                                  #Si le jumper a atteint la taille max du déplacement il la refait dans sens inverse
            self.rect.x += self.pm
            self.distance += self.pm
            self.cinetique = self.masse * (
                        self.velocite ** 2)  # On définit la formule de l'énergie cinétique

            self.rect.y -= self.cinetique  # On applique cette force au jumper
            self.velocite -= 1  # On réduit sa vélocité ce qui réduit la distance parcouru petit a petit

            if self.velocite <= 0:  # Lorsque que le personnage n'a plus de vélocité sa masse est négatif pour qu'il puisse retombé
                self.masse = -1

            if self.velocite == -(
                    self.velocite_in + 1):  # lorsque sa vélocité est égal a sa vélocité initiale négatif (+ 1 car il faut exercer la force quand la vélocité est est égal a celle initial négatif)
                self.masse = 1
                self.randomjump()
       elif self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0 :      #Si le joueur est en collision il perd des point de vie
           self.jeu.personnage.modifier_pv(self.pa)