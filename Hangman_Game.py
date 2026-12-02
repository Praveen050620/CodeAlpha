import random

# List of 5 predefined words
words = ["python", "coding", "planet", "garden", "rocket"]

# Randomly select one word
secret_word = random.choice(words)

# Track progress and guesses
display = ["_"] * len(secret_word)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

print("Welcome to Hangman!")
print(f"The word has {len(secret_word)} letters.")

# Main game loop
while incorrect_guesses < max_incorrect and "_" in display:
    print("\nWord:", " ".join(display))
    print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")
    print(f"Incorrect guesses remaining: {max_incorrect - incorrect_guesses}")

    guess = input("Guess a letter: ").strip().lower()

    # Validate single alphabet letter input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter (a-z).")
        continue

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try another letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                display[index] = guess
        print(f"Good job! '{guess}' is in the word.")
    else:
        incorrect_guesses += 1
        print(f"Sorry, '{guess}' is not in the word.")

# Game over result
if "_" not in display:
    print(f"\nCongratulations! You guessed the word: {secret_word}")
else:
    print(f"\nGame over! You ran out of guesses. The word was: {secret_word}")