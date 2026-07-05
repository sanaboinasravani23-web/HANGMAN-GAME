import random

# Predefined words
word_list = ["apple", "garden", "bridge", "planet", "school"]

# Select a random word
secret_word = random.choice(word_list)

guessed_letters = []
wrong_attempts = 0
max_attempts = 6

print("=" * 35)
print("        HANGMAN GAME")
print("=" * 35)
print("Guess the hidden word one letter at a time.")
print(f"You have {max_attempts} incorrect guesses.\n")

while wrong_attempts < max_attempts:

    current_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            current_word += letter + " "
        else:
            current_word += "_ "

    print("\nWord :", current_word.strip())
    print("Guessed Letters :", " ".join(guessed_letters))
    print("Remaining Wrong Guesses :", max_attempts - wrong_attempts)

    if "_" not in current_word:
        print("\nCongratulations! You guessed the word correctly.")
        print("Word:", secret_word)
        break

    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You have already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct!")
    else:
        wrong_attempts += 1
        print("Incorrect!")

if wrong_attempts == max_attempts:
    print("\nGame Over!")
    print("The correct word was:", secret_word)