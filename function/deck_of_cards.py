import random
def create_deck_cards():
    deck = []
    for i in range(2,11):
        for j in ["♠️","♦️","♥️","♣️"]:
            deck.append((i,j))
    for i in ["J","Q","K"]:
        for j in ["♠️","♦️","♥️","♣️"]:
            deck.append((i,j))
    for i in "A":
        for j in ["♠️","♦️","♥️","♣️"]:
            deck.append((i,j))
    return deck


def mixing(deck):
    for _ in range(100):
        deck.append(deck.pop(random.randint(0,51)))
    return deck

def division(deck):
    player = []
    computer = []
    for i in range(5):
        player.append(deck.pop(i))
        computer.append(deck.pop(i))
    return player,computer


    


    