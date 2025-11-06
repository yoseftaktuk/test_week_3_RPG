
from core.orc import *
from core.my_goblin import Goblin
import random
from core.io import *


class Game:
    def __init__(self):
        self.player = self.create_player()
        self.monster = self.choose_random_monster()

    def start(self):
        print(f'Your player name is {self.player.name} The actor is {self.player.profession}\n'
              f'The monster name is {self.monster.name} His weapon is {self.monster.weapon} His type is {self.monster.type}\n'
              )
        Io().start_manu()
        self.battle()
    def show_manu(self):
        user_input = Io.show_manu()
        if user_input == 'b':
            return True
        else:
            return False
    def create_player(self):
        player = Player('yosef')
        return player

    def choose_random_monster(self):
        monsters = [Orc('Gobi'),Goblin('Bob')]
        monster = monsters[random.randint(0,1)]
        return monster

    def battle(self):
        player_roll = self.roll_dice(6)
        monster_roll = self.roll_dice(6)
        player_roll += self.player.speed
        monster_roll += self.monster.speed
        Io().print_roll(player_roll, monster_roll)
        if player_roll >= monster_roll:
            attack_list = [self.player, self.monster]
        else:
            attack_list = [self.player, self.monster]
        while not self.victory_check():
            user_input =  self.show_manu()
            if user_input:
                attack_list[0].attack(self.player,self.monster)
                attack_list[1].speak()
                attack_list[0], attack_list[1] = attack_list[1], attack_list[0]
            else:
                break
        print(self.victory_check())
    @staticmethod
    def roll_dice(sides):
        if sides == 6:
            roll = random.randint(1,6)
            return roll
        return random.randint(1,20)

    def victory_check(self):
        if self.monster.hp <= 0:
            return 'player won'
        elif self.player.hp <= 0:
            return 'monster won'
        return False
