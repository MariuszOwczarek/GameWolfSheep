from settings import Settings
from animal import Animal
from sheep import Sheep
import pygame
import random


class Wolf(Animal):

    next_id = 1

    def __init__(self, settings: Settings, row, col):
        super().__init__(settings)
        self.id = Wolf.next_id
        Wolf.next_id += 1
        self.size = self.settings.instance_size
        self.energy = self.settings.wolf_energy
        self.color = self.settings.wolf_color
        self.move_cost = self.settings.wolf_move_cost
        self.repro_cost = self.settings.wolf_repro_cost
        self.repro_chance = self.settings.wolf_repro_chance
        self.row = row
        self.col = col
        self.age = self.settings.wolf_age
        self.alive = self.settings.wolf_alive
        self.max_wolf_age = self.settings.max_wolf_age
        self.wolf_idle_cost = self.settings.wolf_idle_cost
        self.vision = self.settings.wolf_vision
        self.allow_diagonal_movement = self.settings.allow_diagonal_movement
        self.max_wolf_population = self.settings.max_wolf_population

    def decide_move(self, game):
        candidates = []
        CARDINAL_MOVEMENTS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        DIAGONALS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        MY_ROW, MY_COL = self.row, self.col

        movements = CARDINAL_MOVEMENTS.copy()
        movements.extend([(0, 0)])
        if self.allow_diagonal_movement:
            movements.extend(DIAGONALS)
            random.shuffle(movements)

        r_min = max(0, MY_ROW - self.vision)
        r_max = min(game.rows-1, MY_ROW + self.vision)
        c_min = max(0, MY_COL - self.vision)
        c_max = min(game.cols-1, MY_COL + self.vision)

        for dr in range(r_min, r_max + 1):
            for dc in range(c_min, c_max + 1):
                cell = game.occupancy[dr][dc]
                if cell is not None and isinstance(cell, Sheep):
                    candidates.append((dr, dc))

        if not candidates:
            for dr, dc in movements:
                new_row = MY_ROW + dr
                new_col = MY_COL + dc

                if (new_row < 0 or new_row >= game.rows or new_col < 0 or
                   new_col >= game.cols):
                    continue

                if game.occupancy[new_row][new_col] is None:
                    return (new_row, new_col)
        else:
            best_sheep = None
            best_distance = 100000

            for r, c in candidates:
                dx = abs(r - MY_ROW)
                dy = abs(c - MY_COL)

                if self.allow_diagonal_movement:
                    # Chebyshev distance (dla ruchów po skosie)
                    dist = max(dx, dy)
                else:
                    # Manhattan distance (gdy wilk nie może po skosie)
                    dist = dx + dy

                if dist < best_distance:
                    best_distance = dist
                    best_sheep = (r, c)

            # Jeśli z jakiegoś powodu nie znaleziono
            if best_sheep is None:
                return None

            target_r, target_c = best_sheep

            # KROK W STRONĘ CELU:
            dr = 0
            if target_r > MY_ROW:
                dr = 1
            elif target_r < MY_ROW:
                dr = -1

            dc = 0
            if target_c > MY_COL:
                dc = 1
            elif target_c < MY_COL:
                dc = -1

            # Jeśli wilk może na skos:
            if self.allow_diagonal_movement:
                new_row = MY_ROW + dr
                new_col = MY_COL + dc
            else:
                # Tylko jeden kierunek na raz
                if dr != 0:
                    new_row = MY_ROW + dr
                    new_col = MY_COL
                else:
                    new_row = MY_ROW
                    new_col = MY_COL + dc

            new_row = min(max(0, new_row), game.rows - 1)
            new_col = min(max(0, new_col), game.cols - 1)

            # Wilk może wejść na owcę (żeby ją zjeść)
            occ = game.occupancy[new_row][new_col]
            if occ is None or isinstance(occ, Sheep):
                return (new_row, new_col)

            return None

    def apply_move_and_eat(self, game):
        new_pos = self.decide_move(game)
        if new_pos is not None:
            new_r, new_c = new_pos
            # USUŃ wilka ze starej pozycji
            game.occupancy[self.row][self.col] = None

            # SPRAWDŹ czy na nowej pozycji jest owca → ZJEDZ
            target = game.occupancy[new_r][new_c]
            if isinstance(target, Sheep) and target in game.sheeps:
                game.sheeps.remove(target)
                self.energy += self.settings.sheep_energy

            # PRZESUŃ WILKA
            self.row = new_r
            self.col = new_c
            game.occupancy[new_r][new_c] = self

            # KOSZT RUCHU
            self.energy -= self.move_cost
        else:
            self.energy -= self.wolf_idle_cost

        if self.energy <= 0:
            self.alive = False

    def try_reproduce(self, game):
        toss = random.random() < self.repro_chance  # toss if chance for birth
        if (self.energy > self.repro_cost and toss and
           len(game.wolves) < self.max_wolf_population):
            pos = self.decide_move(game)
            if pos is not None:
                baby = Wolf(self.settings, pos[0], pos[1])
                baby.energy = self.settings.wolf_energy // 2
                game.wolves.append(baby)
                self.energy -= self.repro_cost
                game.occupancy[pos[0]][pos[1]] = baby

    def update(self, game):
        if not self.alive:
            return

        self.apply_move_and_eat(game)
        self.try_reproduce(game)
        self.age += 1

        if self.age > self.max_wolf_age or self.energy <= 0:
            self.alive = False
            game.occupancy[self.row][self.col] = None
            game.wolves.remove(self)

    def draw(self, screen):
        if not self.alive:
            return

        x = self.col * self.size
        y = self.row * self.size
        pygame.draw.rect(screen, self.color, (x, y, self.size, self.size))
