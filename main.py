def Blackjack_game():
    import art
    import random

    #Deck of cards
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

    def player_score():
        total = 0
        for i in player_list:
            total = i + total
        if 11 in player_list and total >= 22:
            total = total - 10
        return total

    def comp_score():
        total = 0
        for i in computer_list:
            total = i + total
        if 11 in computer_list and total >= 22:
            total = total - 10
        return total
