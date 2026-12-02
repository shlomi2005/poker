poker_values = {2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8,
                9: 9, 10: 10, "J": 11, "Q": 12, "K": 13, "A": 14}


def winnings_management(hand):
    if four(hand):
        return 7
    elif full_house(hand):
        return 6
    elif flash(hand):
        return 5
    elif three(hand):
        return 4
    elif thw_pair(hand):
        return 3
    elif thw(hand):
        return 2


def int_shape(hand):
    integer = sorted([poker_values[i[0]] for i in hand])
    shape = [i[1]for i in hand]
    return integer, shape


def four(hand):
    integer = int_shape(hand)[0]
    if len(set(integer[:-1])) == 1 or len(set(integer[1:])) == 1:
        return True


def full_house(hand):
    integer = int_shape(hand)[0]
    if len(set(integer)) == 2:
        return True


def flash(hand):
    shape = int_shape(hand)[1]
    return len(set(shape)) == 1


def three(hand):
    integer = int_shape(hand)[0]
    booli = []
    for i in set(integer):
        booli.append(integer.count(i) == 3)
    return any(booli)


def thw_pair(hand):
    integer = int_shape(hand)[0]
    if len(set(integer)) == 3:
        return True


def thw(hand):
    integer = int_shape(hand)[0]
    if len(set(integer)) == 4:
        return True


def max_(hand):
    integer = int_shape(hand)[0]
    maxi = max(integer)
    for item in hand:
        if item[0]==maxi:
            return item


# l = [('Q', '♥️'), ('Q', '♣️'), ('Q', '♥️'), (2, '♠️'), ('Q', '♥️')]
