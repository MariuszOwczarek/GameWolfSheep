from animal import Animal
from settings import Settings
import random
import pygame


class Sheep(Animal):

    next_id = 1

    def __init__(self, settings: Settings, row, col):
        super().__init__(settings)
        self.id = Sheep.next_id
        Sheep.next_id += 1
        self.size = self.settings.instance_size
        self.energy = self.settings.sheep_energy
        self.color = self.settings.sheep_color
        self.move_cost = self.settings.sheep_move_cost
        self.repro_cost = self.settings.sheep_repro_cost
        self.row = row
        self.col = col
        self.max_sheep_age = self.settings.max_sheep_age
        self.vision = self.settings.sheep_vision
        self.avoid_radius = self.settings.sheep_avoid_radius
        self.sheep_idle_cost = self.settings.sheep_idle_cost
        self.repro_chance = self.settings.sheep_repro_chance
        self.initial_sheep = self.settings.initial_sheep
        self.allow_diagonal_movement = self.settings.allow_diagonal_movement
        self.max_sheep_population = self.settings.max_sheep_population
        self.alive = self.settings.sheep_alive
        self.age = self.settings.sheep_age

    def decide_move(self, game):
        CARDINAL_MOVEMENTS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        DIAGONALS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        MY_ROW, MY_COL = self.row, self.col

        movements = CARDINAL_MOVEMENTS.copy()
        movements.extend([(0, 0)])
        if self.allow_diagonal_movement:
            movements.extend(DIAGONALS)
            random.shuffle(movements)  # wymieszaj zeby nie szedl po kolei

        for dr, dc in movements:
            new_row = MY_ROW + dr
            new_col = MY_COL + dc

            if (new_row < 0 or new_row >= game.rows or new_col < 0 or
               new_col >= game.cols):
                continue

            if game.occupancy[new_row][new_col] is None:
                return (new_row, new_col)

        return None

    def apply_move(self, game):
        new_pos = self.decide_move(game)
        if new_pos is not None:
            self.row, self.col = new_pos
            self.energy -= self.move_cost
        else:
            self.energy -= self.sheep_idle_cost

        if self.energy <= 0:
            self.alive = False

    def eat_grass(self, game):
        patch = game.grass[self.row][self.col]
        if patch._is_grown:
            self.energy += self.settings.grass_energy
            patch.timer = patch.grass_regrow_time
            patch._is_grown = False

    def try_reproduce(self, game):
        toss = random.random() < self.repro_chance  # toss if chance for birth
        if (self.energy > self.repro_cost and toss and
           len(game.sheeps) < self.max_sheep_population):
            pos = self.decide_move(game)
            if pos is not None:
                baby = Sheep(self.settings, pos[0], pos[1])
                baby.energy = self.settings.sheep_energy // 2
                game.sheeps.append(baby)
                self.energy -= self.repro_cost
                game.occupancy.append(baby)

    def update(self, game):
        if self.alive:
            self.apply_move(game)
            self.eat_grass(game)
            self.try_reproduce(game)
            self.age += 1
            if self.energy <= 0 or self.age >= self.max_sheep_age:
                self.alive = False
                game.sheeps.remove(self)

    def draw(self, screen):
        x = self.col * self.size
        y = self.row * self.size

        if self.alive:
            pygame.draw.rect(screen, self.color,
                             (x, y, self.size, self.size))
