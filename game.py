from settings import Settings, DEFAULT_SETTINGS
import pygame
from grass_patch import GrassPatch
from sheep import Sheep
from wolf import Wolf
import random


class GameSheepWolf:
    def __init__(self, settings: Settings = DEFAULT_SETTINGS):
        self.settings = settings
        self.cols = self.settings.screen_width // self.settings.instance_size
        self.rows = self.settings.screen_height // self.settings.instance_size
        self.grass = [[GrassPatch(self.settings, row, col)
                      for col in range(self.cols)]
                      for row in range(self.rows)]
        self.sheeps = []
        for i in range(self.settings.initial_sheep):
            self.sheeps.append(
                              Sheep(settings,
                                    random.randint(0, self.cols - 1),
                                    random.randint(0, self.rows - 1))
                              )
        self.wolves = []
        for i in range(self.settings.initial_wolves):
            self.wolves.append(
                               Wolf(settings,
                                    random.randint(0, self.cols - 1),
                                    random.randint(0, self.rows - 1))
                              )
        self.occupancy = [[None for _ in range(self.cols)]
                          for _ in range(self.rows)]

        pygame.init()
        self.screen = pygame.display.set_mode((self.settings.screen_width,
                                              self.settings.screen_height))

    def update(self):
        for row in self.grass[:]:
            for patch in row:
                patch.update()
        self.occupancy = [[None for _ in range(self.cols)]
                          for _ in range(self.rows)]

        for sheep in self.sheeps:
            if sheep.alive:
                self.occupancy[sheep.row][sheep.col] = sheep
        for wolf in self.wolves:
            if wolf.alive:
                self.occupancy[wolf.row][wolf.col] = wolf

        for sheep in self.sheeps[:]:
            sheep.update(self)

        for wolf in self.wolves[:]:
            wolf.update(self)

        self.occupancy = [[None for _ in range(self.cols)]
                          for _ in range(self.rows)]

        for sheep in self.sheeps:
            if sheep.alive:
                self.occupancy[sheep.row][sheep.col] = sheep
        for wolf in self.wolves:
            if wolf.alive:
                self.occupancy[wolf.row][wolf.col] = wolf

    def draw(self):
        self.screen.fill(self.settings.dirt_color)

        for row in self.grass:
            for patch in row:
                patch.draw(self.screen)

        for sheep in self.sheeps:
            sheep.draw(self.screen)

        for wolf in self.wolves:
            wolf.draw(self.screen)

    def run(self):
        run = True
        clock = pygame.time.Clock()

        while run:
            clock.tick(self.settings.clock_frames)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False

            self.update()
            self.draw()
            pygame.display.update()
