import pygame, random #On importe le module Pygame et Random

class Zappi(pygame.sprite.Sprite): #On définit la classe Jumper() avec comme argument la fonction des animations des sprites

    def __init__(self, jeu):
        super().__init__()
        self.jeu = jeu #On définit un attribut contenant les fonctions de la classe Jeu()
        self.pv = 300 #On définit un attribut contenant une valeur aléatoire représentant les points de vie du monstre
        self.max_pv = 300                    #On définit un attribut contenant les points de vie maximum du monstre
        self.pa = 3                               #On définit un attribut contenant les points d'attaque du monstre
        self.pm = 1             #On définit un attribut contenant les points de mouvements (ou vélocité) du monstre
        self.cinetique = 0
        self.velocite_in = random.randint(5, 8)
        self.velocite = self.velocite_in
        self.masse = 1
        self.n = 0
        self.image = pygame.image.load('composants/images/personnages/Zappi.png') #On définit un attribut contenant le sprite du zappi
        self.rect = self.image.get_rect()                                         #On définit un attribut contenant la position du zappi
        self.rect.x = 500                                  #On définit un attribut contenant les coordonnées d'apparition en X
        self.rect.y = 500                                   #On définit un attribut contenant les coordonnées d'apparition en Y
        self.image = pygame.transform.scale(self.image, (30, 30))                             #On redimensionne le sprite de notre zappi
        self.distance = 0                        #On définit la distance parcouru
        self.taille_deplacement = 20 * self.pm       #On définit la taille du deplacement
        self.niv1 = False   #On définit une variable pour savoir le passage au niveau 1 et 2
        self.niv2 = False

    def supprimer_zappi(self): #On définit une fonction permettant de supprimer un monstre
        self.jeu.zappis.remove(self)


    def modifier_pv(self, degats): #On définit une fonction permettant de mettre à jour les points de vie du monstre
        self.pv -= degats

        if self.pv <= 0: #Si le monstre n'a plus de points de vie alors on supprime notre monstre via la fonction supprimer_monstre()
            self.supprimer_zappi()
            self.jeu.sound_manager.play_sound('zappi_death_sound')

    def mouvement_zappi(self):                              #On définit une fonction permettant de faire avancer le monstre vers nous
       if not self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0: #Si le monstre n'est pas en collision avec nous et qu'il ne colle pas le bord gauche de l'écran
            if self.taille_deplacement >= self.distance:  # alors le monstre avance vers notre personnage
                self.pm = -self.pm
            if -self.taille_deplacement <= self.distance:
                self.pm = -self.pm
            self.rect.x += self.pm
            self.distance += self.pm
       elif self.jeu.collisions(self, self.jeu.personnages) and self.rect.x > 0 :           #Si le joueur est en collision il perd des point de vie
            self.jeu.personnage.modifier_pv(self.pa)
       if self.pv < 250 and self.niv1 == False:
            self.image = pygame.transform.scale(self.image, (45, 45))
            self.pm = self.pm*2                                              #Si le zappi a des pv inferieur a 250 il passe au niveau 1 et double ses statistiques
            self.pa = self.pa*2
            self.niv1 = True
            self.rect.y -= 15
       if self.pv < 150 and self.niv2 == False:
            self.image = pygame.transform.scale(self.image, (60, 60))        #Si le zappi a des pv inferieur a 150 il passe au niveau 2 et double ses statistiques
            self.pm = self.pm*2
            self.pa = self.pa*2
            self.niv2 = True
            self.rect.y -= 15