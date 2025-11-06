from core.orc import Orc
import random


class Goblin(Orc):
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.type = 'goblin'
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = 1
        self.hp = 20
    def speak(self):
        print(f'The {self.type} {self.name} is Angry!')

    
    @staticmethod
    def roll_dice(sides):
        if sides == 6:
            roll = random.randint(1,6)
            return roll
        return random.randint(1,20)