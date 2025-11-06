
import random
from core.io import Io
from core.player import Player


class Orc(Player):
    def __init__(self,name):
        super().__init__(name)
        self.name = name
        weapon = ['knife','sword', 'axe']
        self.type = 'orc'
        self.speed = random.randint(0, 5)
        self.power = random.randint(10, 15)
        self.armor_rating = random.randint(2,8)
        self.weapon = weapon[random.randint(0,2)]
        self.hp = 50
    def speak(self):
        print(f'the {self.type} {self.name} is Angry!\n'
              f'is amount of life is {self.hp}')

    def attack(self,player,monster):
        roll = self.roll_dice(20) + monster.speed
        if roll > monster.armor_rating:
            monster_roll = self.roll_dice(6)
            damage =  monster_roll + monster.power
            monster.hp -= damage
            return True
        return False
    
    @staticmethod
    def roll_dice(sides):
        if sides == 6:
            roll = random.randint(1,6)
            return roll
        return random.randint(1,20)
    def return_weapon(self):
        if self.weapon == 'knife':
            return 0.5
        elif self.weapon == 'sword':
            return 1
        else:
            return 1.5
a = {1:2,3:4}
print(a[1])
a = Orc('dd')
a.speak()