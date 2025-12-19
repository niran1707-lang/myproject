"""Here I will make the settings for the rocketgame"""
class Settings:
    def __init__(self):
        self.screen_height = 800
        self.screen_width = 1000
        self.bg_color = (0,230,120)
        self.rocket_speed = 2

        self.blast_speed = 1.0
        self.blast_height = 15.0
        self.blast_width = 3.0
        self.blast_speed = 3.0
        self.blast_color = (255,0,0)

        self.fleet_drop_speed = 5
        self.fleet_direction = 1
        self.alien_speed = 5

        self.ship_limit = 3