def Blackjack_game():
    import art
    import random

    #Deck of cards
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

    #winner:
    def conditions():
        if player_score() == 21:
            print("You Won with a Blackjack.")
        elif player_score() == comp_score():
            print("It's draw.")
        elif player_score() > 21:
            print("You went over. You lose")
        elif player_score() > comp_score() and player_score() <= 21:
            print("You win.")
        else:
            print("You lost, because it's lower than the computer.")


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

    # Game choice Sec:
    play_choice = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    if play_choice == "y":
        print(art.logo)
        player_list = random.sample(cards, k=2)
        print(f"\tyour cards: {player_list}, current score: {player_score()}")
        computer_list = random.sample(cards, k=2)
        print(f"\tComputer's first card: {computer_list[0]}")
    else:
        print("")
