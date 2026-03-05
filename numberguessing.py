import random
import os

""" _______           _______  _______  _______          _______          _                 _______  ______   _______  _______ 
(  ____ \|\     /|(  ____ \(  ____ \(  ____ \        (  ___  )        ( (    /||\     /|(       )(  ___ \ (  ____ \(  ____ )
| (    \/| )   ( || (    \/| (    \/| (    \/        | (   ) |        |  \  ( || )   ( || () () || (   ) )| (    \/| (    )|
| |      | |   | || (__    | (_____ | (_____         | (___) |        |   \ | || |   | || || || || (__/ / | (__    | (____)|
| | ____ | |   | ||  __)   (_____  )(_____  )        |  ___  |        | (\ \) || |   | || |(_)| ||  __ (  |  __)   |     __)
| | \_  )| |   | || (            ) |      ) |        | (   ) |        | | \   || |   | || |   | || (  \ \ | (      | (\ (   
| (___) || (___) || (____/\/\____) |/\____) |        | )   ( |        | )  \  || (___) || )   ( || )___) )| (____/\| ) \ \__
(_______)(_______)(_______/\_______)\_______)        |/     \|        |/    )_)(_______)|/     \||/ \___/ (_______/|/   \__/
                                                                                                                            """

LIST = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]

number = random.choice(LIST)


def check_guess():
    choice = int(input("Guess a number between 1 and 100\n "))
    if choice > number:
        print("Too high")
    elif choice < number:
        print("Too low")
    else:
        print(f"Correct! I guessed {number}")
        return "correct"

def choose_difficulty():
    difficulty = input("What difficulty do want to play on 'Hard' or 'Easy'\n").lower()
    if difficulty == "hard":
        return 5
    elif difficulty == "easy":
        return 10

def play_game():
    difficulty = choose_difficulty()
    print(difficulty)
    for x in range(difficulty):
        if check_guess() == "correct":
            break
    print("Oops, you're out of tries")


print("\nWelcome...")
playing = True
while playing:
    play_game()
    play = input("Do you want to play again? 'y' or 'n'")
    if play == "y":
        os.system('cls')
        play_game()
    else:
        print("Thanks for playing")
        playing = False