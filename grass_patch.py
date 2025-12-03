from settings import Settings
import pygame


class GrassPatch:
    def __init__(self, settings: Settings, row, col):
        self.settings = settings
        self._is_grown: bool = True
        self.grass_size = self.settings.instance_size
        self.row = row
        self.col = col
        self.timer = self.settings.grass_regrow_time
        self.grass_regrow_time = self.settings.grass_regrow_time

    def eaten(self):
        self._is_grown = False
        self.timer = self.settings.grass_regrow_time

    def update(self):
        if not self._is_grown:
            self.timer -= 1
            if self.timer <= 0:
                self._is_grown = True
                self.timer = self.settings.grass_regrow_time

    def draw(self, screen):
        x = self.col * self.grass_size
        y = self.row * self.grass_size
        color = (self.settings.grass_color if self._is_grown else
                 self.settings.dirt_color)

        pygame.draw.rect(screen, color,
                         (x, y, self.grass_size, self.grass_size))
