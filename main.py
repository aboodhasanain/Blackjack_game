def Blackjack_game():
    import art
    import random

    #Deck of cards
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

    def player_score():
        total = 0
        for i in player_list:
            total = i + total
        return total

    def comp_score():
        total = 0
        for i in computer_list:
            total = i + total
        return total
