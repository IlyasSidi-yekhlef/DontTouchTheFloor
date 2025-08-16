import pygame  # On importe le module Pygame
from personnage import Personnage  # On importe la classe Personnage du fichier personnage.py
from monstres import Monstre  # On importe la classe Monstre du fichier monstres.py
from plateforme import Plateforme  # On importe la classe Plateforme du fichier plateforme.py
from jumper import Jumper # On importe la classe Jumper du fichier jumper.py
from key import Key # On importe la classe Key du fichier key.py
from door import Door # On importe la classe Door du fichier door.py
from portal import Portal
from zappi import Zappi
from Niveau import *
from pygame import mixer
from sound import SoundManager


# On définit la classe Jeu()
class Jeu:
    def __init__(self):
        self.orientation_personnage = str()  # On définit une variable qui permet de savoir l'orientation du personnage

        self.touches = {}  # On définit un attribut qui stocke les touches utilisées dans un dico
        self.is_playing = False  # On définit un attribut qui signale si le jeu est lancé ou non
        self.img1 = pygame.image.load('composants/images/personnages/Platform.png')
        self.niveaux = Niveau(self)
        self.personnages = pygame.sprite.Group()  # On définit un attribut contenant les sprites des personnages

        self.personnage = Personnage(self)  # On définit un attribut contenant la classe Personnage()
        self.personnages.add(self.personnage)  # On ajoute la classe Personnage() dans le groupe des
        # sprites des personnages ce qui fait apparaitre le personnage
        self.jump = False  # On définit un attribut pour savoir si notre personnage saute ou non

        self.monstres = pygame.sprite.Group()  # On définit un attribut contenant les sprites des monstres
        # On fait appel à la fonction apparaitre_monstre() ce qui fait apparaitre un monstre

        self.jumper = pygame.sprite.Group()  # On définit un attribut contenant les sprites des jumpers

        self.zappis = pygame.sprite.Group()
        self.vit_zappi = 0

        self.key = pygame.sprite.Group()  # On définit un attribut contenant les sprites les clés
        self.apparaitre_key()

        self.doors = Door(self)
        self.door = pygame.sprite.Group()  # On définit un attribut contenant les sprites les portes
        self.apparaitre_door()

        self.portals = Portal(self)
        self.portal = pygame.sprite.Group()  # On définit un attribut contenant les sprites les portes
        self.apparaitre_portal()
        self.n = 0                 #On définit une variable pour le niveau selectoné
        self.done = False          #On créer une variable pour executer une seul fois des fonctions, malheuresement il faut en faire une pour chaque salle du a un problem non réglabe avec door
        self.sound_manager = SoundManager()     #On définit soundmanager pour l'utiliser
        self.faire = 0
        self.faire2=0
        self.faire3=0
        self.faire4=0
        self.faire5=0
        self.faire6=0
        self.faire7=0





    def update(self,screen):  # On définit une fonction qui permet de mettre à jour notre écran de jeu si l'on bouge, tue un monstre etc...


        for pouvoirs in self.personnage.pouvoirs:  # On active l'animation des pouvoirs
            pouvoirs.animation_p()
            if self.orientation_personnage == "droite":
                pouvoirs.mouvement_pouvoir_droite()
            elif self.orientation_personnage == "gauche":
                pouvoirs.mouvement_pouvoir_gauche()
            else:
                pouvoirs.mouvement_pouvoir_droite()

        for monstres in self.monstres:  # On active le mouvement des monstres
            monstres.mouvement_monstre()

        for jumper in self.jumper:  # On active le mouvement des monstres
            jumper.mouvement_jumper()

        for zappi in self.zappis:  # On active le mouvement des monstres
            zappi.mouvement_zappi()

        self.personnage.pouvoirs.draw(screen)  # On affiche les sprites des pouvoirs qui sont utilisés par notre personnage

        self.monstres.draw(screen)  # On affiche les sprites des monstres

        self.jumper.draw(screen)  # On affiche les sprites des jumpers

        self.key.draw(screen)  # On affiche les sprites des keys

        self.door.draw(screen) # On affiche les sprites des doors

        self.portal.draw(screen) # On affiche les sprites des portails

        self.zappis.draw(screen) # On affiche les sprites des zappis

        screen.blit(self.portals.image2,self.portals.rectb)  # On affiche a l'ecran le second portail (qui montre ou le personnage va etre teleporter

        screen.blit(self.personnage.image, self.personnage.rect)  # On affiche le sprite de notre personnage sur l'écran

        screen.blit(self.personnage.bar, self.personnage.rectb)  # On affiche a l'ecran la barre de vie


                                          #Chaque niveau on a peu prés la meme structure ce pourquoi certaine chose ne seronts pas commenter ci-dessous
        if self.n == 0:       #Si n = 0 ,On affiche le niveau 1
            if self.doors.salle == 0:     #Si la salle est = 0 on affiche la salle numéro 1
                test = self.niveaux.Niveau1()      #On récupere la liste des platforme
                test.draw(screen)            #On affiche les platforme
                self.position_portail(-990, -200, -200, -200)        #On positionne le portaille et son endroit de teleportation
                self.position_porte(20, 585,0,50)           #On positionne la porte et son endroit d'appartion du joueur
                self.position_cle(1020, 300)                #On positionne la clef
                if self.done is False :         #Si l'action n'est pas executer on fait
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:                   #Supprimer les monstres
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.apparaitre_key()                     #Apparaitre une clef
                    self.position_monstre(-200,-200,2)
                    self.position_jumper(-200,-200,2)         #Positionner les monstres
                    self.position_zappi(-200,-200,2)
                    self.position_personnage(0,500)
                    self.done = True
            elif self.doors.salle == 1:
                test = self.niveaux.niveau_1_bis()
                jumppad = self.niveaux.jumpad_niveau1_bis2()             #On prend la liste des jump/down pad et on l'affiche
                test.draw(screen)
                jumppad.draw(screen)
                self.position_portail(-990, -200, -200, -200)
                self.position_porte(470, 540, 0, 50)
                self.position_cle(1020, 50)
                if self.faire == 0:
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.apparaitre_key()
                    self.position_monstre(-200, -200, 2)
                    self.position_jumper(-200, -200, 2)
                    self.position_zappi(-200, -200, 2)
                    self.position_personnage(0,50)
                    self.faire = 1

        if self.n == 1:
            if self.doors.salle == 0:
                test = self.niveaux.Niveau_2()
                test.draw(screen)
                jumppad = self.niveaux.jumpad_niveau2()
                jumppad.draw(screen)
                self.position_portail(1000, 310, 0, 85)
                self.position_porte(45, 85,0,50)
                self.position_cle(940, 330)
                if self.faire2 == 0:
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.apparaitre_key()
                    self.apparaitre_monstre()
                    self.apparaitre_jumper()
                    self.apparaitre_zappi()
                    self.position_zappi(300,422,12)
                    self.position_monstre(940,350,10)
                    self.position_jumper(-600,200,15)
                    self.position_personnage(0,60)
                    self.faire2 = 1
            elif self.doors.salle == 1:
                test = self.niveaux.Niveau_2_bis()
                jumppad = self.niveaux.jumppad_niveau_2()
                self.position_portail(990, 20, 0, 20)
                test.draw(screen)
                jumppad.draw(screen)
                self.y_niveau = 50
                self.x_niveau = 0
                self.position_portail(500, 300, 0, 50)
                self.position_porte(1000, 35, 0, 500)
                self.position_cle(20, 500)
                if self.faire3 == 0:
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.apparaitre_key()
                    self.apparaitre_monstre()
                    self.apparaitre_jumper()
                    self.apparaitre_zappi()
                    self.position_zappi(-200, -200, 2)
                    self.position_monstre(940, 430, 10)
                    self.position_jumper(600, 150, 15)
                    self.position_personnage(0,200)
                    self.faire3 = 1
        elif self.n == 2:
            if self.doors.salle == 0:
                test = self.niveaux.Niveau3()
                test.draw(screen)
                speedpad = self.niveaux.Niveau3_speed_pad()        #On récupere la liste des tapis roulants et on les affiches
                jumppad = self.niveaux.Niveau3_Pad()
                speedpad.draw(screen)
                jumppad.draw(screen)
                self.position_porte(1020, 160,0,0)
                self.position_cle(955, 500)
                self.position_portail(955, 600, 0, 20)
                if self.faire4 == 0:
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.apparaitre_key()
                    self.apparaitre_monstre()
                    self.apparaitre_jumper()
                    self.apparaitre_zappi()
                    self.position_monstre(-640, 150, 10)
                    self.position_jumper(-500, 600, 20)
                    self.position_zappi(-500,600,20)
                    self.position_personnage(0,50)
                    self.faire4 = 1
            # self.position_portail(1000, 310, 0, 85)
            # self.position_porte(45, 85, 0, 550)
            # self.position_cle(940, 330)
            # if self.done is False:
            # self.position_monstre(940,350,10)
            # self.position_jumper(600,200,15)
            # self.done = True
            elif self.doors.salle == 1:
                test = self.niveaux.Niveau3_Partie2_1()
                test.draw(screen)
                jumppad = self.niveaux.Niveau3_Partie2_jumpad()
                jumppad.draw(screen)
                self.position_porte(650, 550,0,0)
                self.position_cle(500, 500)
                self.position_portail(955, 600, 0, 20)
                if self.faire5 == 0:
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.supprimer_tout()
                    self.apparaitre_key()
                    self.apparaitre_monstre()
                    self.apparaitre_jumper()
                    self.apparaitre_zappi()
                    self.position_monstre(300, 333, 45)
                    self.position_jumper(800, 333, 45)
                    self.position_zappi(800, 333, 45)
                    self.position_personnage(500,100)
                    self.faire5 = 1
            elif self.doors.salle == 2:
                test = self.niveaux.Niveau3_Partie3()
                test.draw(screen)
                jumppad = self.niveaux.Niveau3_Partie3_jumpad()
                jumppad.draw(screen)
                self.position_porte(1020, 160,0,0)
                self.position_cle(60, 500)
                self.position_portail(300, 600, 0, 20)
                if self.faire6 == 0:
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.apparaitre_key()
                    self.apparaitre_monstre()
                    self.apparaitre_jumper()
                    self.apparaitre_zappi()
                    self.position_monstre(620, 300, 15)
                    self.position_jumper(660, 580, 10)
                    self.position_zappi(920,472,10)
                    self.position_personnage(0,100)
                    self.faire6 = 1
            elif self.doors.salle == 3:
                test = self.niveaux.Niveau3_Partie4()
                test.draw(screen)
                jumppad = self.niveaux.Niveau3_Partie4_jump_pad()
                jumppad.draw(screen)
                speedpad = self.niveaux.Niveau3_Partie4_speed_pad()
                speedpad.draw(screen)
                self.position_porte(150, 35,0,0)
                self.position_cle(170, 200)
                self.position_portail(0, 20, 0, 20)
                if self.faire7 == 0:
                    for monstre in self.monstres:
                        monstre.supprimer_monstre()
                    for jumper in self.jumper:
                        jumper.supprimer_jumper()
                    for zappi in self.zappis:
                        zappi.supprimer_zappi()
                    self.apparaitre_key()
                    self.apparaitre_monstre()
                    self.apparaitre_jumper()
                    self.apparaitre_zappi()
                    self.position_monstre(530, 390, 100)
                    self.position_jumper(530, 390, 100)
                    self.position_zappi(530,390,100)
                    self.position_personnage(0,0)
                    self.faire7 = 1


        if self.jump is False : #La gravité s'active quand le personnage ne saute pas
            self.personnage.rect.y += 24

        if self.touches.get(pygame.K_q) and self.personnage.rect.x > 0 :  # Si la touche Q est pressée et
            self.personnage.deplacement_gauche()  # si le personnage n'est pas collé au bord gauche de l'écran
            self.personnage.animation_g()  # Alors on déplace le personnage à gauche, on déplace la plateforme
            # Plateforme(Jeu()).deplacement_plateforme_droite()
            if len(self.personnage.pouvoirs.sprites()) == 0:
                self.orientation_personnage = "gauche"

        elif self.touches.get(pygame.K_d) and self.personnage.rect.x + self.personnage.rect.width < screen.get_width():  # Si la touche D est pressée et
            self.personnage.deplacement_droite()  # si le personnage n'est pas collé au bord droit de l'écran
            self.personnage.animation_d()  # Alors on déplace le personnage à droite, on déplace la plateforme à gauche
            # Plateforme(Jeu()).deplacement_plateforme_gauche()
            if len(self.personnage.pouvoirs.sprites()) == 0:
                self.orientation_personnage = "droite"

        if self.touches.get(pygame.K_LSHIFT):   # Si le personnage maintient SHIFT il court(augment de vitesse)
            self.personnage.pm = 7
        else:
            self.personnage.pm = 5

        if self.jump is True:  # Si le personnage est en train de sauter
            self.personnage.saut()  # on appelle la fonction qui génère le saut du personnage

            if self.touches.get(pygame.K_d):
                self.personnage.animation_s_d()  # et on lance l'animation du saut vers la droite du personnage

            if self.touches.get(pygame.K_q):
                self.personnage.animation_s_g()  # et on lance l'animation du saut vers la gauche du personnage
        if self.personnage.rect.y > 671:
            self.personnage.rect.y = 670
        if self.personnage.rect.y < 0:
            self.personnage.rect.y = 1

        self.personnage.lifebar()  # On actualise la barre de pv


        pygame.display.update()  # On met à jour l'écran du jeu

        for event in pygame.event.get():  # On récupère tous les évènements de notre jeu
            if event.type == pygame.QUIT:  # Si on décide de fermer la fenêtre du jeu
                running = False  # alors on signale que le jeu n'est plus en cours d'utilisation
                pygame.quit()  # et on ferme le programme

            elif event.type == pygame.KEYDOWN:  # Si une touche est pressée
                self.touches[event.key] = True  # alors la valeur de la clé de la touche
                # du dico self.touches est alors True

                if event.key == pygame.K_f:  # Si la touche f est pressée alors on fait appel à la fonction
                    self.personnage.utiliser_pouvoir()  # la fonction qui permet d'utiliser un pouvoir

                if self.jump is False:
                    if event.key == pygame.K_SPACE:  # Si la barre d'espace est pressée
                        self.jump = True  # alors on signale que le joueur est en train de sauter et joue le son du saut
                        self.sound_manager.play_sound('jump_sound2')
                """if event.key is pygame.K_p: #Si touche P est pressée
                    pause = True                #on met le jeu en pause
                    if event.key is pygame.K_p: #Lorsqu'on represse la touche P
                        pause = False                  #on reprend notre partie
"""

            elif event.type == pygame.KEYUP:  # Lorsqu'on relache une touche,
                self.touches[event.key] = False  # la valeur de la clé de la touche
                # du dico self.touches est alors False

    def collisions(self, sprite,group):  # On définit une fonction qui permet de savoir si un sprite est en collision avec un groupe de sprites
        return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)

    def apparaitre_monstre(self):  # On définit la fonction qui permet de faire apparaitre les monstres
        monstre = Monstre(self)
        self.monstres.add(monstre)  # On ajoute un monstre au groupe de sprites des monstres

    def apparaitre_jumper(self):  # On définit la fonction qui permet de faire apparaitre les jumpers
        jumper = Jumper(self)
        self.jumper.add(jumper)

    def apparaitre_zappi(self):  # On définit la fonction qui permet de faire apparaitre les zappis
        zappi = Zappi(self)
        self.zappis.add(zappi)

    def apparaitre_key(self):  # On définit la fonction qui permet de faire apparaitre les clés
        key = Key(self)
        self.key.add(key)

    def apparaitre_door(self):  # On définit la fonction qui permet de faire apparaitre les portes
        door = Door(self)
        self.door.add(door)

    def apparaitre_portal(self):  # On définit la fonction qui permet de faire apparaitre les portails
        portal = Portal(self)
        self.portal.add(portal)

    def position_portail(self,x,y,xperso,yperso):
        for portal in self.portal:
            portal.rect.x = x
            portal.rect.y = y                                #Definit la position et l'apparition du joueur pour le portail
            portal.rectb.x = xperso
            portal.rectb.y = yperso
            portal.teleportation(xperso,yperso)

    def position_porte(self,x,y,x_perso,y_perso):
        for door in self.door:
            door.rect.x = x
            door.rect.y = y                            #Definit la position et l'apparition du joueur pour la porte
            door.ouvrir_porte(x_perso,y_perso)


    def position_cle(self,x,y):
        for key in self.key:
            key.rect.x = x                #Definit la position de la clef
            key.rect.y = y
            key.prendre_key()

    def position_monstre(self,x,y,d):
        for monstre in self.monstres:
            monstre.rect.x = x
            monstre.rect.y = y
            monstre.taille_deplacement = d*4               #Definit la position et taille de déplacement du monstre

    def position_jumper(self,x,y,d):
        for jumper in self.jumper:
            jumper.rect.x = x
            jumper.rect.y = y
            jumper.taille_deplacement = d*3                #Definit la position et taille de déplacement du jumper

    def position_zappi(self,x,y,d):
        for zappi in self.zappis:
            zappi.rect.x = x
            zappi.rect.y = y                  #Definit la position et taille de déplacement du zappi
            zappi.taille_deplacement = d

    def position_personnage(self,x,y):
        self.personnage.rect.y = y            #Fonction pour definir la positon du personnage(non utiliser mais aurait pu etre tres utile
        self.personnage.rect.x = x

    def supprimer_tout(self):
        for zappi in self.zappis:
            zappi.supprimer_zappi()
        for monstre in self.monstres:
            monstre.supprimer_monstre()        #Supprime tout les monstres
        for jumper in self.jumper:
            jumper.supprimer_jumper()
    def reset(self):
        self.faire = 0
        self.faire2=0                 #Renetialise chaque action pour les réexecuter (utilisé au game over)
        self.faire3=0
        self.faire4=0
        self.faire5=0
        self.faire6=0
        self.faire7=0