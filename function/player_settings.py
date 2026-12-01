from validation import check_player
def show_cards_player(player):
    print("Your hand: ",end="")
    for i , card in enumerate(player,1): 
        print(f"[{i}] {card} | ",end="")
    
def user_selection(player):
    selection = input("""
Enter the cards you wish to remove, 
with spaces between the numbers. 
You may select up to three cards. 
Press Enter to continue without replacing any cards.
""").split()
    return selection

def exchange(selection,player,deck):
    if check_player(selection):
        temp = player[:]
        for select in selection:
            temp.remove(player[int(select)-1])
            temp.append(deck.pop())
        player = temp
        return(player)


