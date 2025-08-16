import pygame
class SoundManager:

    def __init__(self):
        self.sounds = {
            'jump_sound': pygame.mixer.Sound("composants/sons/effect/jump1.mp3"),          #On importe tout les effets a jouer(certain son unitilser car rajouter des sons aléatoire etait une possibilité
            'jump_sound2': pygame.mixer.Sound("composants/sons/effect/jump2.mp3"),
            'jump_sound3': pygame.mixer.Sound("composants/sons/effect/jump3.mp3"),
            'key_sound': pygame.mixer.Sound("composants/sons/effect/clef.mp3"),
            'death_player': pygame.mixer.Sound("composants/sons/effect/playerdeath1.mp3"),
            'death_player2': pygame.mixer.Sound("composants/sons/effect/playerdeath3.mp3"),
            'death_player3': pygame.mixer.Sound("composants/sons/effect/playerdeath3.mp3"),
            'door_sound': pygame.mixer.Sound("composants/sons/effect/porte.mp3"),
            'teleport_sound': pygame.mixer.Sound("composants/sons/effect/teleport1.mp3"),
            'teleport_sound2': pygame.mixer.Sound("composants/sons/effect/teleport2.mp3"),
            'win_sound': pygame.mixer.Sound("composants/sons/effect/victoire.mp3"),
            'zappi_death_sound': pygame.mixer.Sound("composants/sons/effect/zappideath.mp3"),
            'jumperdeath': pygame.mixer.Sound("composants/sons/effect/jumperdeath.mp3"),

            'tir_sound': pygame.mixer.Sound("composants/sons/effect/tir.mp3"),
            'mort_monstre': pygame.mixer.Sound("composants/sons/effect/mort_monstre.mp3"),


        }

    def play_sound(self,name):           #On défini une fonction qui joue un son demander
        self.sounds[name].play()