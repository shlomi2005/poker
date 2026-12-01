def check_player(selection):
    if len(selection)>3:
        return False
    for i in selection:
        if int(i) not in range(1,6):
            return False
    else:
        return True
    