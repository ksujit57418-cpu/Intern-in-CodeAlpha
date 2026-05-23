import random


WORDS = ["python", "laptop", "school", "garden", "planet", "computer", "hangman", "programming", "challenge", "developer", "sujit", "algorithm" ]
MAX_WRONG_GUESSES = 7



def show_word(secret_word, guessed_letters):
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    return display.strip()


def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = []
    wrong_guesses = 0

    print("Welcome to Hangman Game!")
    print("Guess the word one letter at a time.")
    print("You can make only 7 incorrect guesses.")

    while wrong_guesses < MAX_WRONG_GUESSES:
        print("\nWord:", show_word(secret_word, guessed_letters))
        print("Wrong guesses:", wrong_guesses, "/", MAX_WRONG_GUESSES)
        print("Guessed letters:", guessed_letters)

        guess = input("Enter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Incorrect guess!")
            wrong_guesses += 1

        word_completed = True
        for letter in secret_word:
            if letter not in guessed_letters:
                word_completed = False
                break

        if word_completed:
            print("\nCongratulations! You guessed the word:", secret_word)
            break
    else:
        print("\nGame over! The correct word was:", secret_word)


play_hangman()
