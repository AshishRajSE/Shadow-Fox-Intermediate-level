import random

words = ["python", "computer", "hangman", "student", "college"]

word = random.choice(words)

guessed = ""
attempts = 6

print("Welcome to Hangman!")
print("Total chances are 6")

while attempts > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("Word:", display)

    if display == word:
        print("You Win!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in word:
        guessed += guess
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong!")
        print("Attempts left:", attempts)

if attempts == 0:
    print("\nYou Lose!")
    print("The word was:", word)