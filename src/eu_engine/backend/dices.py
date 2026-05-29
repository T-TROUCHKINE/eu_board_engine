import random
from enum import StrEnum

random.seed()

class Dice:
    def __init__(self):
        self.faces = [i for i in range(6)]

    def toss(self):
        face = random.randrange(len(self.faces))
        return self.faces[face]

class DiceFaces(StrEnum):
    INFANTRY = "Infantry touch"
    INFANTRY_DOUBLE = "Infantry double touch"
    CAVALRY = "Cavalry touch"
    CANNON = "Cannon touch"
    
class InfantryDice(Dice):
    def __init__(self):
        super().__init__()
        self.faces = [DiceFaces.INFANTRY] * 3 + [DiceFaces.INFANTRY_DOUBLE] + [DiceFaces.CAVALRY] + [DiceFaces.CANNON]

class CavalryDice(Dice):
    def __init__(self):
        super().__init__()
        self.faces = [DiceFaces.INFANTRY] + [DiceFaces.INFANTRY_DOUBLE] + [DiceFaces.CAVALRY] * 3 + [DiceFaces.CANNON]

class CannonDice(Dice):
    def __init__(self):
        super().__init__()
        self.faces = [DiceFaces.INFANTRY] + [DiceFaces.INFANTRY_DOUBLE] + [DiceFaces.CAVALRY] + [DiceFaces.CANNON] * 3

class DiceSet():
    """A set of dices which can be tossed all at once.

    """
    def __init__(self, dices):
        self.dices = dices
        self.result = None
        self.init_result()

    def init_result(self):
        assert self.result == None
        self.clear_result()

    def clear_result(self):
        self.result = {
            DiceFaces.INFANTRY: 0,
            DiceFaces.INFANTRY_DOUBLE: 0,
            DiceFaces.CAVALRY: 0,
            DiceFaces.CANNON: 0,
        }

    def toss(self):
        for dice in self.dices:
            self.result[dice.toss()] += 1
