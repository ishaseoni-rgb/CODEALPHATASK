import random

words = ["apple", "chair", "pyhton", "river", "tiger"]

secret_word = random.choice(words)
guessed = ["_"] * len(secret_word)

incorrect_guesses = 0
max_guesses = 6
guessed_letters = []

print("Welcome to Hangman!")
print("Guess the word:", "".join(guessed))

while incorrect_guesses < max_guesses and"_" in guessed:
    letter = input("\nEnter a letter:").lower()

    if letter in guessed_letters:
        print("you already guessed that letter. Try another.")
        continue

    guessed_letters.append(letter)

    if letter in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == letter:
                guessed[i] = letter
        print("Good guess!")
    else:
        incorrect_guesses += 1
        print("Word:", " ".join(guessed))

if "_" not in guessed:
    print("\n congratulations! You guessed the word:", secret_word)
else:
    print("\n You lost! The correct word was:", secret_word)
