from settings import Settings


class Animal:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.size = 0
        self.color = None
        self.energy = 0
        self.move_cost = 0
        self.repro_cost = 0
