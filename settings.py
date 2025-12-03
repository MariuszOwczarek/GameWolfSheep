from dataclasses import dataclass


@dataclass
class Settings:
    # other data
    screen_width: int = 400
    screen_height: int = 400
    clock_frames: int = 2
    instance_size: int = 20
    allow_diagonal_movement = True
    grass_regrow_time: int = 15
    grass_color: tuple = (0, 200, 0)
    dirt_color: tuple = (205, 133, 63)
    grass_energy: int = 10
    # wolf Data
    initial_wolves: int = 2
    wolf_color: tuple = (255, 0, 0)
    wolf_energy: int = 100
    wolf_age = 0
    max_wolf_age = 25
    wolf_move_cost: int = 2
    wolf_repro_cost: int = 50
    wolf_repro_chance: float = 0.05
    wolf_vision: int = 60
    wolf_alive = True
    max_wolf_population = 5
    wolf_idle_cost: int = 1
    # sheep Data
    initial_sheep: int = 20
    sheep_color: tuple = (240, 240, 240)
    sheep_energy: int = 50
    sheep_age = 0
    max_sheep_age = 35
    sheep_vision: int = 5
    sheep_avoid_radius: int = 3
    sheep_idle_cost: float = 0.5
    sheep_move_cost: int = 1
    sheep_repro_cost: int = 50
    sheep_repro_chance: float = 0.05
    max_sheep_population: int = 200
    sheep_alive = True


DEFAULT_SETTINGS = Settings()
