import random

# Predefined word list
words = ["python", "apple", "computer", "coding", "india"]

# Randomly choose a word
secret_word = random.choice(words)

# Empty list to store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
wrong_guesses = 0
max_wrong_guesses = 6

print("===== Welcome to Hangman Game =====")

# Main game loop
while wrong_guesses < max_wrong_guesses:

    # Display the word with blanks
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player won
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!")

    # Correct guess
    elif guess in secret_word:
        print("Correct Guess!")
        guessed_letters.append(guess)

    # Wrong guess
    else:
        print("Wrong Guess!")
        guessed_letters.append(guess)
        wrong_guesses += 1

    # Remaining chances
    print("Remaining Wrong Guesses:", max_wrong_guesses - wrong_guesses)

# If player loses
if wrong_guesses == max_wrong_guesses:
    print("\n❌ Game Over! The word was:", secret_word)