from deck_of_cards import create_deck_cards,mixing,division
from player_settings import show_cards_player,user_selection,exchange
def start():
    print("""=== welcome to the poker ===""")
    deck = mixing(create_deck_cards())
    player,computer = division(deck)
    show_cards_player(player)
    selection = user_selection(player)
    player_hand = exchange(selection,player,deck)
    


start()