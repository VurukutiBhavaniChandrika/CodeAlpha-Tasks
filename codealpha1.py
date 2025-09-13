import random

# List of 5 predefined words
word_list = ["apple", "table", "plant", "house", "candy"]

# Randomly select a word from the list
word = random.choice(word_list)

# Create a list to display the guessed word with underscores
guessed_word = ["_"] * len(word)

# Maximum number of incorrect guesses
max_attempts = 6
attempts_left = max_attempts

# List to store already guessed letters
guessed_letters = []

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")

# Game loop
while attempts_left > 0 and "_" in guessed_word:
    print("\n Word:", " ".join(guessed_word))
    guess = input("Enter a letter: ").lower()

    # Validate input
    if not guess.isalpha() or len(guess) != 1:
        print("  Please enter a single alphabet letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print(" You've already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print(" Good job! That letter is in the word.")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        attempts_left -= 1
        print(f" Oops! Wrong guess. Attempts left: {attempts_left}")

# Game result
if "_" not in guessed_word:
    print("\n Congratulations! You guessed the word:", word)
else:
    print("\n Game over. The correct word was:", word)