import random
from hangman_words import word_list

word = random.choice(word_list)

guessed = ""
for char in word:
    guessed += "_"
attempts = 6
guessed_letters = []

print("Welcome to Hangman")

while attempts > 0 and "_" in guessed:
    print("Word:", " ".join(guessed))
    print("Guessed letters:", guessed_letters)
    print("Remaining attempts:", attempts)

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You have already guessed that letter.")

    elif guess in word:
        print("Good guess")
        guessed_letters.append(guess)

    else:
        attempts -= 1
        print("Wrong guess!")

    print("Guessed letters so far:", ", ".join(sorted(list(guessed_letters))))

if "_" not in guessed:
    print(f"Congratulation! You guessed the word: {word}")
else:
    print(f"Game over! The word was: {word}")
