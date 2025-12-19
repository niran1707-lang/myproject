"""Here I will make the rocket game"""
import pygame
import sys
from settings import Settings
from rocket import Rocket
from blast import Blast
from Little_alien import Alien
from time import sleep
from gamestats import GameStats
from button import Button

class RocketGame:
    def __init__(self):
        """This will be the main initialization of the rocket game"""
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.stats = GameStats(self)

        pygame.display.set_caption("The rocket game")
        self.rocket = Rocket(self)
        self.blasts = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

        self.play_button = Button(self, "Play Niran")

    def run_game(self):
        """This method is going to make the game run"""
        while True:
            self._check_events()
            if self.stats.game_active:
                self.rocket.update()
                self.blasts.update()
                self._update_blasts()
                self._update_aliens()

            self._update_screen()

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.aliens.empty()
            self.blasts.empty()
            self._create_fleet()
            self.rocket.center_ship()

            sleep(0.5)
        else:
            self.stats.game_active = False

    def _check_aliens_bottom(self):
        screen_rect = self.screen.get_rect()
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit()
                break



    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.rocket, self.aliens):
            self._ship_hit()
        self._check_aliens_bottom()

    def _create_fleet(self):
        alien = Alien(self)
        alien_width,alien_height = alien.rect.size
        available_space_x = self.settings.screen_width - ( 2 * alien_width)
        number_aliens_x = available_space_x // (2 * alien_width)

        rocket_height = self.rocket.rect.height
        available_space_y = (self.settings.screen_height - (3 * alien_height) - rocket_height)
        number_rows = available_space_y // (2 * alien_height)

        for row_number in range(number_rows):
            for alien_number in range(number_aliens_x):
                self._create_alien(alien_number, row_number)

    def _check_fleet_edges(self):
        """Respond appropriately if any alien has reach the edge"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the entire fleet and change the fleet's direction"""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _create_alien(self,alien_number,row_number):
        alien = Alien(self)
        alien_width,alien_height = alien.rect.size
        alien.x = alien_width + 2 * alien_number * alien_width
        alien.rect.x = alien.x
        alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
        self.aliens.add(alien)


    def _update_blasts(self):
        for blast in self.blasts.copy():
            if blast.direction == 'up' and blast.rect.bottom <= 0:
                self.blasts.remove(blast)
            elif blast.direction == 'right' and blast.rect.left >= self.settings.screen_width:
                self.blasts.remove(blast)
            elif blast.direction == 'left' and blast.rect.right <= 0:
                self.blasts.remove(blast)
        self._check_alien_blast_collusions()

    def _check_alien_blast_collusions(self):
        collision = pygame.sprite.groupcollide(self.aliens,self.blasts,True,True)
        if not self.aliens:
            self.blasts.empty()
            self._create_fleet()

    def _check_events(self):
        """Responds to any key presses and other events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Goodbye Niran")
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_k_down_events(event)
            elif event.type == pygame.KEYUP:
                self._check_k_up_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        if self.play_button.rect.collidepoint(mouse_pos):
            self.stats.game_active = True


    def _check_k_down_events(self,event):
        if event.key == pygame.K_RIGHT:
            self.rocket.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.rocket.moving_left = True
        elif event.key == pygame.K_UP:
            self.rocket.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.rocket.moving_down = True
        elif event.key == pygame.K_SPACE:
            self._fire_blast('up')  # Shoot up
        elif event.key == pygame.K_r:
            self._fire_blast('right')  # Shoot right
        elif event.key == pygame.K_l:
            self._fire_blast('left')  # Shoot left
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_k_up_events(self,event):
        if event.key == pygame.K_RIGHT:
            self.rocket.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.rocket.moving_left = False
        elif event.key == pygame.K_UP:
            self.rocket.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.rocket.moving_down = False

    def _fire_blast(self,direction='up'):
        new_blast = Blast(self, direction)
        self.blasts.add(new_blast)

    def _update_screen(self):
        """Updates the images on the screen and fips to the new screen"""
        """Redraw the screen during each pass of the loop"""
        self.screen.fill(self.settings.bg_color)
        """Make the most recently drawn screen visible"""
        self.rocket.blitme()

        for blast  in self.blasts.sprites():
            blast.draw_blast()

        if not self.stats.game_active:
            self.play_button.draw_button()
        self.aliens.draw(self.screen)

        pygame.display.flip()





if __name__ == "__main__":
    rg = RocketGame()
    rg.run_game()

