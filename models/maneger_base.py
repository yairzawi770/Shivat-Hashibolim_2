from models.building import Hous
from models.soldier import Soldier


class ManegerBase:
    def __init__(self, soldiers: list[list[str]], houses:list[list[str]] ):
        self.soldiers = list[Soldier]
        self.houses = list[Hous]

