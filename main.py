#On importe la bibliothèque pygame puis la bibliothèque maths.
import pygame
import math
# On importe depuis le fichier jeu.py toute la classe jeu et ses fonctions.
from jeu import Jeu

#On initialise notre projet.
pygame.init()

#Création d'une fenêtre.
size_x, size_y = 1080, 720
# on définit le titre de la fênetre pygame comme le nom de notre jeu.
pygame.display.set_caption("Don't touch the floor")

screen = pygame.display.set_mode((size_x, size_y))

#On charge notre arrière plan dans la variable background.
background = pygame.image.load('composants/images/menu/background_sun.png')
background_settings = pygame.image.load('composants/images/menu/background_sun.png')



# import la bannière
banner = pygame.image.load('composants/images/menu/banner.png')
# On définit la taille de la banière par rapport à l'écran
banner = pygame.transform.scale( banner,(700,150))
#On récupére le rectangle de notre image .png afin de l'utiliser.
banner_rect = banner.get_rect()
#On définit les coordonées x et y de la bannière.
banner_rect.x = 190
banner_rect.y = 220

#on charge le background pour les settings.
background_settings2 = pygame.image.load('composants/images/menu/background_settings.png')
# on redimensionne le background des paramètres.
background_settings2= pygame.transform.scale(background_settings2,(1080,720))

#on charge le background pour le menu help.
background_help = pygame.image.load('composants/images/menu/background_help.png')
# on redimensionne le background du menu help.
background_help= pygame.transform.scale(background_help,(1080,720))

#on charge le background pour le game over.
background_game_over = pygame.image.load('composants/images/menu/background_game_over.png')
# on redimensionne le background du game over.
background_game_over= pygame.transform.scale(background_game_over,(1080,720))

#On ajoute le bouton de retour pour la game over
left_button_game_over = pygame.image.load('composants/images/menu/Back.png')
left_button_game_over = pygame.transform.scale(left_button_game_over,(90,70))
left_button_game_over_rect = left_button_game_over.get_rect()
left_button_game_over_rect.x = 990
left_button_game_over_rect.y = 550



#importer et charger le bouton play qui permet de lancer une partie.
#on redimensionne la taille du bouton pour jouer dans le menu.
# On récupère le rectangle autours du bouton play
# on définit la position en x et y du bouton play.
play_button = pygame.image.load('composants/images/menu/button.png')
play_button = pygame.transform.scale(play_button,(90,70))
play_button_rect = play_button.get_rect()
play_button_rect.x = math.ceil(screen.get_width() / 2.25)
play_button_rect.y = math.ceil(screen.get_height() / 1.90)

#Importer et charger le setting button qui permet de changer les paramètres de notre jeu.
#on redimensionne la taille du bouton paramètres  dans le menu.
# On récupère le rectangle autours du bouton paramètres.
# on définit la position en x et y du bouton paramètres.

setting_button = pygame.image.load('composants/images/menu/settings.png')
setting_button = pygame.transform.scale(setting_button,(90,70))
setting_button_rect = setting_button.get_rect()
setting_button_rect.x = math.ceil(screen.get_width() / 3)
setting_button_rect.y = math.ceil(screen.get_height() / 1.90)

#Importer et charger le button close qui permet de fermer la fênetre de jeu
#on redimensionne la taille du bouton pour fermer la fênetre menu.
# On récupère le rectangle autours du bouton close.
# on définit la position en x et y du bouton close.
close_button = pygame.image.load('composants/images/menu/close.png')
close_button = pygame.transform.scale(close_button,(90,70))
close_button_rect = close_button.get_rect()
close_button_rect.x = math.ceil(screen.get_width() / 1.80)
close_button_rect.y = math.ceil(screen.get_height() / 1.90)

#importer et charger le bouton retour des settings qui permet depuis le menu des paramètres de retourner au menu de base
#on redimensionne la taille du bouton .
# On récupère le rectangle autours du bouton.
# on définit la position en x et y du bouton.
left_button_settings = pygame.image.load('composants/images/menu/Back.png')
left_button_settings = pygame.transform.scale(left_button_settings,(90,70))
left_button_settings_rect = left_button_settings.get_rect()
left_button_settings_rect.x = 560
left_button_settings_rect.y = 500

# Importer et charger les bouttons 1 , 2 et 3 pour les niveaux.

Level_1 = pygame.image.load('composants/images/menu/niveau_1.png')
Level_2 = pygame.image.load('composants/images/menu/niveau_2.png')
Level_3 = pygame.image.load('composants/images/menu/niveau_3.png')

Level_1 = pygame.transform.scale(Level_1,(90,70))
Level_2 = pygame.transform.scale(Level_2,(90,70))
Level_3 = pygame.transform.scale(Level_3,(90,70))

Level_1_rect = Level_1.get_rect()
Level_2_rect = Level_2.get_rect()
Level_3_rect = Level_3.get_rect()

Level_1_rect.x = 370
Level_2_rect.x = 370
Level_3_rect.x = 370

Level_1_rect.y = 230
Level_2_rect.y = 325
Level_3_rect.y = 420


#On charge notre jeu
jeu = Jeu()

#Creation d'une boucle pour laisser la fenêtre affichée tant que l'on ne la ferme pas
fenetre_jeu = True

# On définit menu_niveaux (qui est le menu des niveaux)
menu_niveaux = False

#On definit menu_help (qui est le menu des touches du jeu)
menu_help = False

#On définit le game_over
game_over = False

while True:

    # Boucle while pour laisser le menu ouvert tant que le jeu ne se met pas en on
    while fenetre_jeu:

        # On met à jour l'arrière plan
        pygame.display.update()

        #On applique notre arrière plan
        screen.blit(background, (-200, -80))

        # avoir la position de la souris
        Menu_Mouse_Pos = pygame.mouse.get_pos()

        # Vérifier le jeu a start ou non 
        if jeu.is_playing:
            jeu.update(screen)

            if jeu.personnage.rect.y == 670 or jeu.personnage.pv <= 0:
                jeu.sound_manager.play_sound('death_player2')          #On joue le son de mort du personnage
                jeu.personnage.rect.y = 500
                fenetre_jeu = False
                game_over = True

            # vérifier si le jeu n'as pas start
        else:
            # ajouter le screen de début
            # ajouter les boutons play , settings et close au menu de base.
            screen.blit(banner, banner_rect)
            screen.blit(play_button, play_button_rect)
            screen.blit(setting_button, setting_button_rect)
            screen.blit(close_button, close_button_rect)

        #Ligne de code pour récupérer les événements clique de souris et préssion de touche.
        for event in pygame.event.get():
            # si l'évent est égale à pygame.quit
            if event.type == pygame.QUIT:
                # alors on met le jeu en off puis on  ferme la fênetre de jeu
                fenetre_jeu = False
                pygame.quit()
            # si l'event est une un pression de touche
            elif event.type == pygame.KEYDOWN:
                # on se réfère aux events dans le jeu.py
                jeu.touches[event.key] = True
                #si on appuie sur la touche f on utilise le pouvoir
                if event.key == pygame.K_f:
                    jeu.personnage.utiliser_pouvoir()
                # si on appuie sur la touche espace on fait sauter le personnage
                elif event.key == pygame.K_SPACE:
                    jeu.personnage.saut()




            #si l'event est égale à lorsque on retire le doigt de la touche alors on ne peux pas déclancher un événement
            elif event.type == pygame.KEYUP:
                jeu.touches[event.key] = False




            elif event.type == pygame.MOUSEBUTTONDOWN:
                # verif pour savoir si la souris est en collision avec le button play
                if play_button_rect.collidepoint(event.pos):
                    # on définit le menu settings à True
                    menu_niveaux = True
                    # on définit le menu de base à False
                    fenetre_jeu = False
                    # tant que le mennu settings est égale à True.
                    menu_help = False


                    while menu_niveaux:

                        # On met à jour l'arrière plan pour les settings.
                        pygame.display.update()

                        # On applique notre arrière plan des settings
                        # On applique les bouttons musique gauche et droite puis le boutton mussique et retour en arrière.
                        screen.blit(background_settings2, (0, 0))
                        screen.blit(left_button_settings, left_button_settings_rect)
                        screen.blit(Level_1, Level_1_rect)
                        screen.blit(Level_2, Level_2_rect)
                        screen.blit(Level_3, Level_3_rect)

                        # avoir la position de la souris
                        Menu_Mouse_Pos = pygame.mouse.get_pos()

                        # Vérifier si  le jeu a start ou non.
                        if jeu.is_playing:
                            jeu.update(screen)
                            # vérifier si le jeu n'as pas start

                        # menu settings ( les touches et intéractions )
                        # Pour les évenements
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:

                                pygame.quit()
                            # Si l'événement est un clique de souris alors on effectue des actions.
                            elif event.type == pygame.MOUSEBUTTONDOWN:
                                if Level_1_rect.collidepoint(event.pos):
                                    jeu.is_playing = True
                                    menu_niveaux = False
                                    fenetre_jeu = True
                                    jeu.n = 0              #le niveau est a 0
                                    
                                    musique = pygame.mixer_music.load('composants/sons/ost/Musique1.mp3')
                                    play = pygame.mixer.music.play(loops=-1)
                                    pygame.mixer.music.set_volume(0.1)
                                
                                elif Level_2_rect.collidepoint(event.pos):
                                    jeu.is_playing = True
                                    menu_niveaux = False
                                    fenetre_jeu = True
                                    jeu.n = 1

                                    musique = pygame.mixer_music.load('composants/sons/ost/Musique2.mp3')
                                    play = pygame.mixer.music.play(loops=-1)
                                    pygame.mixer.music.set_volume(0.025)    


                                
                                elif Level_3_rect.collidepoint(event.pos):
                                    jeu.is_playing = True
                                    menu_niveaux = False
                                    fenetre_jeu = True
                                    jeu.n = 2

                                    musique = pygame.mixer_music.load('composants/sons/ost/Musique3.mp3')
                                    play = pygame.mixer.music.play(loops=-1)
                                    pygame.mixer.music.set_volume(0.025)
            

                                """elif Level_1_rect.collidepoint(event.pos):

                                elif Level_1_rect.collidepoint(event.pos):"""

                                # Si on clique sur le boutton settings dans le menu de base
                                if left_button_settings_rect.collidepoint(event.pos):
                                    # Alors on ferme le menu de base et on ouvre le mennu des paramètres.
                                    fenetre_jeu = True
                                    menu_niveaux = False

                    # Si button stop = close la fênetre
                elif close_button_rect.collidepoint(event.pos):
                    # on ferme le menu de base.
                    fenetre_jeu = False

                elif setting_button_rect.collidepoint(event.pos):
                    menu_help = True
                    menu_niveaux = False
                    fenetre_jeu = False

                    while menu_help:
                        # On met à jour l'arrière plan pour les settings.
                        pygame.display.update()

                        # On applique notre arrière plan des settings
                        # On applique les bouttons musique gauche et droite puis le boutton mussique et retour en arrière.
                        screen.blit(background_help, (0, 0))
                        screen.blit(left_button_settings, left_button_settings_rect)
                        left_button_settings_rect.x = 990
                        left_button_settings_rect.y = 550
                        # avoir la position de la souris
                        Menu_Mouse_Pos = pygame.mouse.get_pos()

                        # Vérifier si  le jeu a start ou non.
                        if jeu.is_playing:
                            jeu.update(screen)
                            # vérifier si le jeu n'as pas start

                        # menu settings ( les touches et intéractions )
                        # Pour les évenements?
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                pygame.quit()
                            # Si l'événement est un clique de souris alors on effectue des actions.
                            elif event.type == pygame.MOUSEBUTTONDOWN:
                                if left_button_settings_rect.collidepoint(event.pos):
                                    menu_help = False
                                    fenetre_jeu = True

    while game_over:

        jeu.personnage.havekey = False
        jeu.done = False
                        
        # On met à jour l'arrière plan pour les settings.
        pygame.display.update()

        # On applique notre arrière plan des settings
        # On applique le boutton deretour en arrière.
        screen.blit(background_game_over, (0, 0))
        screen.blit(left_button_game_over, left_button_game_over_rect)

        # On met à jour l'arrière plan pour les settings.
        pygame.display.update()

        # avoir la position de la souris
        Menu_Mouse_Pos = pygame.mouse.get_pos()

        #Si on clique sur le bouton pour fermer la fenêtre alors on quite le jeu
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        # Si l'événement est un clique de souris alors on effectue des actions.
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if left_button_game_over_rect.collidepoint(event.pos):
                    game_over = False
                    jeu.is_playing = False
                    menu_niveaux = False
                    fenetre_jeu = True
                    jeu.done = False
                    jeu.doors.salle = 0         #On rénetialise les actions a executer qu'une seul fois
                    jeu.reset()
                    jeu.personnage.pv = 100                        #On soigne le joueur(renetialise ses pv)
                    jeu.supprimer_tout()                          #On supprime tout les ennemis

                












