import random

def hangman():
    words = ["python", "coding", "laptop", "science", "keyboard"]
    word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6

    print("Welcome to Hangman Game!")

    while incorrect_guesses < max_incorrect:
        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Wrong guesses left:", max_incorrect - incorrect_guesses)
        print("Guessed letters:", ', '.join(guessed_letters) if guessed_letters else "None")

        if "_" not in display:
            print("\nCongratulations! You guessed the word:", word)
            break

        guess = input("Enter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess! '{}' is in the word.".format(guess))
        else:
            incorrect_guesses += 1
            print("Wrong! '{}' is not in the word.".format(guess))
    else:
        print("\nGame Over! The word was:", word)

hangman()
