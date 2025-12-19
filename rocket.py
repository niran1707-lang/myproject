"""Here I will initalize the rocket itself"""
import pygame
from settings import Settings


class Rocket:
    def __init__(self,rg_game):
        """In here will be my attempt to initalize a rocket"""
        self.screen = rg_game.screen
        self.screen_rect = rg_game.screen.get_rect()
        self.settings = rg_game.settings

        """Load the ship"""
        self.image = pygame.image.load("final_rocket.png")

        self.new_width = self.image.get_width() // 2
        self.new_height = self.image.get_height() // 2
        self.small_image = pygame.transform.scale(self.image, (self.new_width, self.new_height))
        self.rect = self.small_image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)



    def update(self):
        """This method updates the current action of the avatar."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.rocket_speed
        if  self.moving_left and self.rect.left > 0:
            self.x -= self.settings.rocket_speed
        if self.moving_up and self.rect.top > 0:
            self.y -= self.settings.rocket_speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.rocket_speed
        self.rect.x = self.x
        self.rect.y = self.y


    def blitme(self):
        """This method drives the ship at its current location"""
        self.screen.blit(self.small_image,self.rect)

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)