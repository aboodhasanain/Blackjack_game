# Blackjack Game

A simple command-line Blackjack game written in Python. You play against the computer: try to get as close to 21 as you can without going over.

```
.------.            _     _            _    _            _
|A_  _ |.          | |   | |          | |  (_)          | |
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   <
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |
      `------'                           |__/
```

## Features

- Play as many rounds as you like against the computer
- Aces count as 11, or as 1 when 11 would put you over 21
- Getting 21 wins the round, and 21 with your first two cards is an instant Blackjack
- When you stand, the computer draws one more card if its score is 16 or lower
- No external libraries, only the Python standard library

## Requirements

- Python 3.6 or newer

## Getting Started

Clone the repository and run the game:

```bash
git clone https://github.com/aboodhasanain/Blackjack_game.git
cd Blackjack_game
python main.py
```

## How to Play

1. Type `y` to start a game.
2. You and the computer each get two cards. You can see your cards and the computer's first card. If your first two cards make 21, you win straight away with a Blackjack.
3. Type `y` to draw another card (hit), or `n` to keep your hand (stand). The round ends as soon as your score reaches 21 or more.
4. Once you stand, the computer draws one more card if its score is 16 or lower.
5. The final hands are shown and the winner is announced.
6. Type `y` to play again, or `n` to quit.

## Rules

| Card | Value |
| --- | --- |
| 2 to 10 | Face value |
| Jack, Queen, King | 10 |
| Ace | 11, or 1 if 11 would make the hand go over 21 |

- **Blackjack:** an Ace and a 10-value card as your first two cards wins the round straight away.
- **21:** reaching 21 by drawing more cards also wins the round.
- **Bust:** going over 21 loses the round straight away.
- **Draw:** if both scores are the same, the round is a draw.
- Otherwise, the higher score wins.
- Each hand starts with two different cards. Every card drawn after that is a random value from 2 to 11, so the same card can come up more than once.

## Example Game

```
	your cards: [3, 10], current score: 13
	Computer's first card: 10
Type 'y' to get another card, type 'n' to pass: y
	Your cards: [3, 10, 6], current score: 19
	Computer's first card: 10
Type 'y' to get another card, type 'n' to pass: n
	Your final hand: [3, 10, 6], final score: 19
	Computer's final hand: [10, 2, 3], final score: 15
You win.
Do you want to play a game of Blackjack? Type 'y' or 'n': n
```

## Project Structure

```
Blackjack_game/
├── main.py     # Game logic: dealing, scoring, turns and the replay loop
├── art.py      # ASCII art logo shown at the start of each game
└── README.md
```
