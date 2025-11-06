

class Io:
    def start_manu(self):
        while True:
            player_input = input(f'To start press s')
            if player_input == 's':
                break
    @staticmethod
    def print_roll(player,monster):
        print('The player rolled the dice', player,'And the monster came out',monster )
    @staticmethod
    def show_manu():
        while True:
            user_input = input('For war press b\n To exit press e')
            if user_input == 'b':
                break
            elif user_input == 'e':
                return False
        return True