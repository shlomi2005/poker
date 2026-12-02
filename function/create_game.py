from deck_of_cards import create_deck_cards, mixing, division
from player_settings import show_cards_player, user_selection, exchange
from winnings_management import winnings_management, max_, int_shape,poker_values



def start():
    print("""=== welcome to the poker ===""")
    deck = mixing(create_deck_cards())
    player, computer = division(deck)
    show_cards_player(player)
    selection = user_selection(player)
    player_hand = exchange(selection, player, deck)
    win_player = winnings_management(player_hand)
    win_computer = winnings_management(computer)

    if win_computer in [5, 6, 7]:
        win_computer = win_computer
    else:
        int_ = int_shape(computer)[0]
        rm = sorted([i for i in int_ if int_.count(i) == 1])[:3]
        for i, item in enumerate(computer):
            if item[0] in rm:
                computer[i]= deck.pop(0)
        win_computer = winnings_management(computer)

    if type(win_player)==int and type(win_computer) == tuple:
        return "player win"
    elif type(win_player)==tuple and type(win_computer) == int:
        return "computer win"
    elif type(win_player)==tuple and type(win_computer) == tuple:
        if win_player[0]>win_computer[0]:
            return "player win"
        elif win_player[0]<win_computer[0]:
            return "computer win"
    elif type(win_player)==int and type(win_computer) == int:
        if win_player>win_computer:
            return "player win"
        elif win_player<win_computer:
            return "computer win"
        elif win_player == win_computer:
            winner_pl = sorted(player, key=lambda p: player.count(p),reverse=True)
            winner_co = sorted(computer, key=lambda c: computer.count(c),reverse=True)
            if winner_pl[0]>winner_co[0]:
                return "player win"
            elif winner_pl[0]<winner_co[0]:
                return "computer win"








print(start())
