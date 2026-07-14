import random

print("================================")
print(" Welcome to Hangman Game ")
print("================================")

words = ["Messi", "Cristiano", "Neymar", "Debruyne", "Haaland"]

secret_word = random.choice(words).lower()

guessed_letters = []

wrong_guesses = 0

while True:

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1:
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct!")
    else:
        print("Wrong!")
        wrong_guesses += 1

    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"

    print(display)
    print("Wrong guesses:", wrong_guesses, "/6")
    print("Guessed Letters:", " ".join(guessed_letters))

    if "_" not in display:
        print("Congratulations! You Won!")
        break

    if wrong_guesses == 6:
        print("Game Over!")
        print("The word was:", secret_word)
        break