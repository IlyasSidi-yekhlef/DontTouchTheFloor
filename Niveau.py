from plateforme import Plateforme
from jumppad import Jumppad
from speedpad import SpeedPad
import pygame


class Niveau:
    def __init__(self,jeu):                      #On peut changer l'image de n'importe qu'elle type de platforme
        self.imgplat= pygame.image.load('composants/images/personnages/Platform.png')   #load l'image de la plateforeme
        self.imgmur= pygame.image.load('composants/images/personnages/Wall.png')        #load l'image du mur
        self.imgjump = pygame.image.load('composants/images/personnages/Jumppad.png')   #load l'image de la plateforeme de saut(jumppad)
        self.imgdown = pygame.image.load('composants/images/personnages/DownPad.png')   #load l'image de la plateforeme down pad
        self.imgspeed_droite = pygame.image.load('composants/images/personnages/SpeedPad Droite.png') #load l'image de la plateforeme convoyeur vers la droite (speedpad)
        self.imgspeed_gauche = pygame.image.load('composants/images/personnages/SpeedPad Gauche.png') #load l'image de la plateforeme convoyeur vers la gauche   (speedpad)
        self.jeu = jeu

# la procédure de création de niveau est la meme pour tout les dossier,nous allons donc prendre commenter le niveaux 1 pour exemple
    def niveau_1_bis(self):
        test = pygame.sprite.Group() # création d'un groupe qui va lister toute les plateforme du niveaux
        test_liste = Plateforme(self.jeu, -5, 150, 75, 100, self.imgplat) # on initialise une première fois la plateforme pour que le self.platefore est les bonne valeur
        test2 = test_liste.rezize()    # on resize l'image donner au bonne valeur
        test_liste = Plateforme(self.jeu, -5, 150, 75, 100, test2)  # on initialise une deuxième fois avec la nouveal image resize
        test_liste.collision()   # on aplique les collision sur la plateforme
        test.add(test_liste) # on ajoute cette plateforme dans le group
        #############################################
        test_liste = Plateforme(self.jeu, 155, 250, 130, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 155, 250, 130, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        ############################################
        test_liste = Plateforme(self.jeu, 155, 50, 130, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 155, 50, 130, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        ############################################
        test_liste = Plateforme(self.jeu, 450, 150, 200, 50, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 380, 150, 200, 100, test2)
        test_liste.collision()
        test.add(test_liste)
        ############################################
        test_liste = Plateforme(self.jeu, 650, 100, 100, 100, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 650, 100, 100, 100, test2)
        test_liste.collision()
        test.add(test_liste)
        ############################################
        test_liste = Plateforme(self.jeu, 800, 100, 400, 50, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 800, 100, 400, 50, test2)
        test_liste.collision()
        test.add(test_liste)

        return test   # on return le group de plateforme

    # meme chose pour les plateforme spécial, seule les variable change
    def jumpad_niveau1_bis2(self):
        jumpad = pygame.sprite.Group()
        jumpad_liste = Jumppad(self.jeu, 300, 600, 200, 100, 1, self.imgjump) # le 1 définie le jumpad , -1 l'initialise en downpad
        jumpad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 400, 600, 200, 200, 1, jumpad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)

        return jumpad





    def Niveau1(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, 0, 650, 100, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 0, 650, 100, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        #####################################
        test_liste = Plateforme(self.jeu, 162, 550, 100, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 162, 550, 100, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        test_liste = Plateforme(self.jeu, 350, 500, 100, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 350, 500, 100, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        test_liste = Plateforme(self.jeu, 500, 450, 75, 300, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 500, 450, 75, 300, test2)
        test_liste.collision()
        test.add(test_liste)
        test_liste = Plateforme(self.jeu, 650, 500, 100, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 650, 500, 75, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        test_liste = Plateforme(self.jeu, 800, 450, 100, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 800, 450, 100, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        test_liste = Plateforme(self.jeu, 970, 400, 130, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 970, 400, 130, 75, test2)
        test_liste.collision()

        test.add(test_liste)

        return test


    def Niveau_2(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, -5, 100, 100, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, -5, 150, 100, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 150,-50, 50, 350, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 150, -50, 50, 350, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 150, 500, 50, 350, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 150, 470, 50, 350, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 275, 450, 75, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 275, 450, 75, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 450, 600, 75, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 450, 650, 75, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 600, 650, 75, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 600, 650, 75, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 710, 550, 75, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 710, 550, 75, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu,810, 450, 75, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 810, 450, 75, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 920, 380, 200, 100, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 920, 380, 75, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################

        return test
    def jumpad_niveau2(self):
        jumpad = pygame.sprite.Group()
        jumpad_liste = Jumppad(self.jeu, 300, 600, 100, 200, -1, self.imgdown)
        jumpad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 400, 300, 100, 100, -1, jumpad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)

        return jumpad

    def Niveau_2_bis(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, -5, 600, 100, 150, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, -5, 600, 100, 150, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 470, 540, 100, 150, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 470, 540, 100, 150, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 620, 460, 800, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 620, 460, 800, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 500, 350, 100, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 500, 350, 100, 150, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 300, 350, 100, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 300, 350, 100, 150, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu,-20, 275, 300, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, -20, 275, 300, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 350, 175, 100, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 350, 175, 100, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        #############################################
        test_liste = Plateforme(self.jeu, 700, 100, 800, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 700, 100, 800, 75, test2)
        test_liste.collision()
        test.add(test_liste)


        return test

    def jumppad_niveau_2(self):
        jumpad = pygame.sprite.Group()
        jumpad_liste = Jumppad(self.jeu, 200, 600, 200, 100, 1, self.imgjump)
        jumppadresize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 200, 600, 200, 100, 1, jumppadresize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        #####################################
        jumpad_liste = Jumppad(self.jeu, 550, 175, 100, 75, 1, self.imgjump)
        jumppadresize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 550, 175, 100, 75, 1, jumppadresize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        #####################################
        jumpad_liste = Jumppad(self.jeu, 400, 75, 100, 75, -1, self.imgdown)
        jumppadresize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 400, 75, 100, 75, -1, jumppadresize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)


        return jumpad

    def Niveau3(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, -5, 600, 50, 650, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, -5, 100, 50, 650, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 100, -50, 50, 550, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 100, -50, 50, 550, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 100, 620, 60, 150, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 100, 620, 60, 150, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 250, 150, 60, 600, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 250, 150, 60, 600, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 400, 400, 60, 600, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 400, 400, 60, 600, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 400, -50, 60, 300, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 400, -50, 60, 300, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 700, 400, 50, 100, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 700, 400, 50, 100, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 910, 250, 50, 600, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 910, 250, 50, 600, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 1000, 200, 100, 600, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 1000, 200, 100, 600, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################

        return test

    def Niveau3_Pad(self):
        jumpad = pygame.sprite.Group()
        jumpad_liste = Jumppad(self.jeu, 200, 600, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 200, 600, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 200, 500, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 200, 500, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 200, 400, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 200, 400, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 200, 300, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 200, 300, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 200, 200, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 200, 200, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 800, 350, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 800, 350, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################

        return jumpad

    def Niveau3_speed_pad(self):
        speedpad = pygame.sprite.Group()
        speedpad_liste = SpeedPad(self.jeu, 500, 350, 150, 100, self.imgspeed_gauche, -8)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 500, 350, 150, 100, speedad_resize, -8)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################

        return speedpad

    def Niveau3_P_1(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, 540, 600, 50, 650, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 50, 100, 50, 650, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################

    def Niveau3_Partie2_1(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, 540, 100, 75, 650, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 540, 100, 75, 650, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 100, 360, 900, 75, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 100, 360, 900, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 400, 600, 75, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 400, 600, 75, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 250, 540, 75, 150, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 250, 540, 75, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 100, 600, 75, 50, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 100, 600, 75, 50, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 350, 200, 100, 60, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 350, 200, 100, 60, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 850, 600, 100, 60, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 850, 600, 100, 60, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 620, 620, 150, 60, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 620, 620, 150, 60, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################

        return test

    def Niveau3_Partie2_jumpad(self):
        jumpad = pygame.sprite.Group()
        jumpad_liste = Jumppad(self.jeu, 50, 550, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 50, 600, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 0, 450, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 0, 450, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)

        return jumpad

    def Niveau3_Partie3(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, -1, 350, 75, 100, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, -1, 350, 75, 100, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 700, -50, 75, 475, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 700, -50, 75, 475, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 555, 330, 150, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 555, 330, 150, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 1050, 300, 150, 75, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 1050, 300, 150, 75, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################

        return test

    def Niveau3_Partie3_jumpad(self):
        jumpad = pygame.sprite.Group()
        jumpad_liste = Jumppad(self.jeu, 50, 600, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 50, 600, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 160, 350, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 160, 350, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 300, 300, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 300, 300, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 420, 250, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 420, 250, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 650, 600, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 650, 600, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 800, 600, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 800, 600, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 900, 500, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 900, 500, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 1000, 400, 65, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 1000, 400, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################

        return jumpad

    def Niveau3_Partie4(self):
        test = pygame.sprite.Group()
        test_liste = Plateforme(self.jeu, 75, -50, 60, 550, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 75, -50, 60, 550, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 75, 415, 900, 60, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 75, 415, 900, 60, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 75, 100, 900, 60, self.imgmur)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 75, 100, 900, 60, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################
        test_liste = Plateforme(self.jeu, 250, 250, 100, 60, self.imgplat)
        test2 = test_liste.rezize()
        test_liste = Plateforme(self.jeu, 250, 250, 100, 60, test2)
        test_liste.collision()
        test.add(test_liste)
        ###########################################


        return test


    def Niveau3_Partie4_speed_pad(self):
        speedpad = pygame.sprite.Group()
        speedpad_liste = SpeedPad(self.jeu, -20, 620, 150, 100, self.imgspeed_droite, 6) # les speed pad son initialiser avec la dernière valeur, positif veut dire que le convoyeur vas vers la droite
        speedad_resize = speedpad_liste.rezize()                                         # négatif veut dire qu'il va vers la gauche
        speedpad_liste = SpeedPad(self.jeu, -20, 620, 150, 100,speedad_resize,6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 220, 620, 150, 100, self.imgspeed_gauche, -6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 220, 620, 150, 100, speedad_resize, -6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 440, 620, 150, 100, self.imgspeed_droite, 6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 440, 620, 150, 100, speedad_resize, 6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 660, 620, 150, 100, self.imgspeed_gauche, -6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 660, 620, 150, 100, speedad_resize, -6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 880, 620, 150, 100, self.imgspeed_droite, 6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 880, 620, 150, 100, speedad_resize, 6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 400, 250, 100, 60, self.imgspeed_gauche, -6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 400, 250, 100, 60, speedad_resize, -6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 720, 250, 100, 60, self.imgspeed_droite, 6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 720, 250, 100, 60, speedad_resize, 6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 880, 250, 100, 60, self.imgspeed_gauche, -6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 880, 250, 100, 60, speedad_resize, -6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################
        speedpad_liste = SpeedPad(self.jeu, 560, 250, 100, 60, self.imgspeed_droite, 6)
        speedad_resize = speedpad_liste.rezize()
        speedpad_liste = SpeedPad(self.jeu, 560, 250, 100, 60, speedad_resize, 6)
        speedpad_liste.collision()
        speedpad.add(speedpad_liste)
        ###########################################

        return speedpad

    def Niveau3_Partie4_jump_pad(self):
        jumpad = pygame.sprite.Group()
        jumpad_liste = Jumppad(self.jeu,1000, 500, 50, 65, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 1000, 500, 65, 65, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 150, 300, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 150, 300, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 1020, 150, 50, 50, 1, self.imgjump)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 1020, 150, 50, 50, 1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 850, 80, 50, 50, -1, self.imgdown)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 850, 80, 50, 50, -1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 750, 80, 50, 50, -1, self.imgdown)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 750, 80, 50, 50, -1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 650, 80, 50, 50, -1, self.imgdown)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 650, 80, 50, 50, -1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 550, 80, 50, 50, -1, self.imgdown)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 550, 80, 50, 50, -1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 450, 80, 50, 50, -1, self.imgdown)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 450, 80, 50, 50, -1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 350, 80, 50, 50, -1, self.imgdown)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 350, 80, 50, 50, -1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################
        jumpad_liste = Jumppad(self.jeu, 250, 80, 50, 50, -1, self.imgdown)
        jupad_resize = jumpad_liste.rezize_jumppad()
        jumpad_liste = Jumppad(self.jeu, 250, 80, 50, 50, -1, jupad_resize)
        jumpad_liste.collision_jumppad()
        jumpad.add(jumpad_liste)
        ###########################################

        return jumpad