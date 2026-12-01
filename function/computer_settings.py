poker_values = {2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:8, 9:9, 10:10, "J":11, "Q":12, "K":13, "A":14}

def sorting(hand:list[tuple]):
    sorted(hand ,key=lambda k :k[0])
    return hand


def flash(hand):
    flash = {}
    for i in hand:
        if i[0] not in flash:
            flash[i[0]]=1
        else:
            flash[i[0]]+=1
    if len(flash)==1:
        return True
    return None




print(flash([('Q', '♥️'), ('Q', '♣️'), ('Q', '♥️'), (2, '♠️'), ('Q', '♥️')]))



            

# l = [('Q', '♥️'), ('Q', '♣️'), ('Q', '♥️'), (2, '♠️'), ('Q', '♥️')]
# ll = [poker_values[i[0]] for i in l]
# print(sorted(ll))
