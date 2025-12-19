"""Here we will create the blast for my rocket"""
import pygame
from pygame.sprite import Sprite

class Blast(Sprite):
    def __init__(self,ai_game,direction='up'):
        """Here we will initalize the bullet class"""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.blast_color
        self.rect = pygame.Rect(0,0,self.settings.blast_width, self.settings.blast_height)
        self.direction = direction

        if self.direction == 'up':
            self.rect.midtop = ai_game.rocket.rect.midtop

        elif self.direction == 'right':
            self.rect.midright = ai_game.rocket.rect.midright
            self.rect = pygame.Rect(0, 0, self.settings.blast_height, self.settings.blast_width)
            self.rect.midright = ai_game.rocket.rect.midright

        elif self.direction == 'left':
            self.rect.midleft = ai_game.rocket.rect.midleft
            self.rect = pygame.Rect(0, 0, self.settings.blast_height, self.settings.blast_width)
            self.rect.midleft = ai_game.rocket.rect.midleft


        self.y = float(self.rect.y)
        self.x = float(self.rect.x)

    def update(self):
        if self.direction == 'up':
            self.y -= self.settings.blast_speed
            self.rect.y = self.y
        elif self.direction == 'right':
            self.x += self.settings.blast_speed
            self.rect.x = self.x
        elif self.direction == 'left':
            self.x -= self.settings.blast_speed
            self.rect.x = self.x

    def draw_blast(self):
        pygame.draw.rect(self.screen, self.color, self.rect)