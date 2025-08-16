import pygame #On importe le module Pygame

class Animation_sprite(pygame.sprite.Sprite): #On définit la classe Animation_sprite()
    def __init__(self, nom_sprite):
        super().__init__()
        self.image = pygame.image.load('composants/images/personnages/' + nom_sprite + '.png') #On définit un attribut contenant le premier sprite de l'animation
        self.image_base = 0                                   #On définit un attribut contenant l'index du sprite à utiliser par default
        self.sprites_d = animations_sprites.get('Player_d')  #On définit un attribut contenant les sprites de l'animation droite du personnage
        self.sprites_g = animations_sprites.get('Player_g')  #On définit un attribut contenant les sprites de l'animation gauche du personnage
        self.sprites_s_d = animations_sprites.get('Player_s_d')  #On définit un attribut contenant les sprites de l'animation du saut vers la droite du personnage
        self.sprites_c_d = animations_sprites.get('Player_c_d') #On définit un attribut contenant les sprites de l'animation de la chute vers la droite du personnage
        self.sprites_s_g = animations_sprites.get('Player_s_g')  #On définit un attribut contenant les sprites de l'animation du saut vers la gauche du personnage
        self.sprites_c_g = animations_sprites.get('Player_c_g') #On définit un attribut contenant les sprites de l'animation de la chute vers la gauche du personnage
        self.sprites_p = animations_sprites.get('Pouvoir') #On définit un attribut contenant les sprites de l'animation duy pouvoir

    def animation_droite(self): #On définit la fonction permettant de réaliser l'animation droite du personnage
        self.image_base += 1 #Lorsque la fonction animation_droite, on incrémente de 1 image_base ce qui va changer l'index du sprite à afficher
        if self.image_base >= len(self.sprites_d): #Si l'index du sprite sélectionné est supérieur ou égal au nombre de sprites contenu dans sprites_d
            self.image_base = 0 #alors on recommence par le sprite avec l'index 0
        self.image = self.sprites_d[self.image_base] #On change le sprite de notre animation par le nouveau 

    def animation_gauche(self): #On définit la fonction permettant de réaliser l'animation gauche du personnage
        self.image_base += 1 #Lorsque la fonction animation_gauche, on incrémente de 1 image_base ce qui va changer l'index du sprite à afficher
        if self.image_base >= len(self.sprites_g): #Si l'index du sprite sélectionné est supérieur ou égal au nombre de sprites contenu dans sprites_g
            self.image_base = 0 #alors on recommence par le sprite avec l'index 0
        self.image = self.sprites_g[self.image_base] #On change le sprite de notre animation par le nouveau 

    def animation_saut_droite(self): #On définit la fonction permettant de réaliser l'animation du saut vers la droite du personnage
        self.image_base += 1 #Lorsque la fonction animation_saut, on incrémente de 1 image_base ce qui va changer l'index du sprite à afficher
        if self.image_base >= len(self.sprites_s_d): #Si l'index du sprite sélectionné est supérieur ou égal au nombre de sprites contenu dans sprites_s
            self.image_base = 0 #alors on recommence par le sprite avec l'index 0
        self.image = self.sprites_s_d[self.image_base] #On change le sprite de notre animation par le nouveau 

    def animation_saut_gauche(self): #On définit la fonction permettant de réaliser l'animation du saut vers la gauche du personnage
        self.image_base += 1 #Lorsque la fonction animation_saut, on incrémente de 1 image_base ce qui va changer l'index du sprite à afficher
        if self.image_base >= len(self.sprites_s_g): #Si l'index du sprite sélectionné est supérieur ou égal au nombre de sprites contenu dans sprites_s
            self.image_base = 0 #alors on recommence par le sprite avec l'index 0
        self.image = self.sprites_s_g[self.image_base] #On change le sprite de notre animation par le nouveau 

    def animation_chute_droite(self): #On définit la fonction permettant de réaliser l'animation de la chute vers la droite du personnage
        self.image_base += 1 #Lorsque la fonction animation_chute, on incrémente de 1 image_base ce qui va changer l'index du sprite à afficher
        if self.image_base >= len(self.sprites_c_d): #Si l'index du sprite sélectionné est supérieur ou égal au nombre de sprites contenu dans sprites_c
            self.image_base = 0 #alors on recommence par le sprite avec l'index 0
        self.image = self.sprites_c_d[self.image_base] #On change le sprite de notre animation par le nouveau 
    
    def animation_chute_gauche(self): #On définit la fonction permettant de réaliser l'animation de la chute vers la gauche du personnage
        self.image_base += 1 #Lorsque la fonction animation_chute, on incrémente de 1 image_base ce qui va changer l'index du sprite à afficher
        if self.image_base >= len(self.sprites_c_g): #Si l'index du sprite sélectionné est supérieur ou égal au nombre de sprites contenu dans sprites_c
            self.image_base = 0 #alors on recommence par le sprite avec l'index 0
        self.image = self.sprites_c_g[self.image_base] #On change le sprite de notre animation par le nouveau 

    def animation_pouvoir(self): #On définit la fonction permettant de réaliser l'animation du pouvoir
        self.image_base += 1 #Lorsque la fonction animation_pouvoir, on incrémente de 1 image_base ce qui va changer l'index du sprite à afficher
        if self.image_base >= len(self.sprites_p): #Si l'index du sprite sélectionné est supérieur ou égal au nombre de sprites contenu dans sprites_p
            self.image_base = 0 #alors on recommence par le sprite avec l'index 0
        self.image = self.sprites_p[self.image_base] #On change le sprite de notre animation par le nouveau 


def initialiser_animation_sprites(nom_sprite, nom_dossier, nbr_sprites): #On définit une fonction permettant de récupérer tous les sprites de notre animation
    sprites = [] #On initialise un tableau qui va contenir les liens des sprites de notre animation
    dossier_sprites = "composants/images/personnages/" + nom_dossier + "/" + nom_sprite  #On initialise une chaîne de caractère contenant le repertoire de nos sprites
    for num_sprite in range(1,nbr_sprites): #Pour chaque indice de nos sprites
        image_dossier_sprites = dossier_sprites + " " + str(num_sprite) + '.png' #On récupère le chemin d'accès du sprite
        sprites.append(pygame.image.load(image_dossier_sprites))               #et on l'ajoute dans notre tableau sprites

    return sprites #On retourne notre tableau contenant les sprites de notre animation

animations_sprites = { #On initialise toutes nos animations et on les stocke dans le dictionnaire animations_sprites
    'Player_d' : initialiser_animation_sprites('Player','running_right',6),
    'Player_g' : initialiser_animation_sprites('Player','running_left',6),
    'Player_s_d' : initialiser_animation_sprites('Player','jumping_right',3),
    'Player_c_d' : initialiser_animation_sprites('Player','falling_right',5),
    'Player_s_g' : initialiser_animation_sprites('Player','jumping_left',3),
    'Player_c_g' : initialiser_animation_sprites('Player','falling_left',5),
    'Pouvoir' : initialiser_animation_sprites('Pouvoir','pouvoirs',6),
}