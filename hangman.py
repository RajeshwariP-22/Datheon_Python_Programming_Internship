
import random

def get_word():
    try:
        with open('wordslist.txt', 'r') as f:
            words_list = f.read().splitlines()
        return random.choice(words_list)
    except FileNotFoundError:
        print("wordslist.txt not found.")
        exit()

def hangman():
    chosen_word = get_word()
    display = ["_"] * len(chosen_word)
    guessed_letters = set()  

    end_of_loop = False
    lives = 6

    print("\n----------Welcome to Hangman----------\n")
    print("Guess the word:- ", ' '.join(display))
    print(f"Lives: {lives}")

    while not end_of_loop:
        guess = input("Guess a Letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter (a-z).")
            continue
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue
        else:
            guessed_letters.add(guess)

        if guess not in chosen_word:
            lives -= 1

        for index, char in enumerate(chosen_word):
            if char == guess:
                display[index] = guess

        print(' '.join(display))
        print(f"Lives: {lives}")

        if "_" not in display:
            print("You Win!")
            end_of_loop = True

        if lives == 0:
            print("You Lose")
            print(f"The word was: {chosen_word}")
            end_of_loop = True

while True:
    ask = input("Do you want to play Hangman? (y/n): ").lower()
    if ask in ('y', 'yes'):
        hangman()
    elif ask in ('n', 'no'):
        print("Program Exit Successful")
        break
    else:
        print("Invalid input. Please enter 'y' or 'n'.")