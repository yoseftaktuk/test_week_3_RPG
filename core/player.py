import random
from abc import ABC, abstractmethod
class Iplayer(ABC):

    @abstractmethod
    def speak(self):
        pass

    def attack(self):
        pass



class Player(Iplayer):
    def __init__(self,name):
        profession_list = ['fighter', 'cure']
        self.name = name
        self.hp = 50
        self.speed = random.randint(5,10)
        self.power = random.randint(5,10)
        self.armor_rating =random.randint(5,15)
        self.profession = profession_list[random.randint(0,1)]
        self.set_power()
    def speak(self):
        print(f'{self.name} got an attack\n'
              f'His amount of life is {self.hp}')

    def attack(self,player, monster):
        attack = self.roll_dice(20) + player.speed
        if attack > monster.armor_rating:
            player_roll = self.roll_dice(6)
            damage = player_roll + player.power
            monster.hp -= damage
            return True
        return False

    def set_power(self):
        if self.profession == 'fighter':
            self.power += 2

    @staticmethod
    def roll_dice(sides):
        if sides == 6:
            roll = random.randint(1,6)
            return roll
        return random.randint(1,20)



