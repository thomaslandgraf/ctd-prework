import random

def guessing_game():
    # Number guessing game: player chooses difficulty (Easy = 10 attempts, Hard = 5)
    # and gets higher/lower hints to guess a random number between 1 and 100.
    
    game_difficulty = input("Choose a difficulty. Type 'easy' or 'hard' : ")
    num_of_attempts = 0
    the_number = random.randint(1,100)

    if game_difficulty == "easy":
        num_of_attempts = 10
    else:
        num_of_attempts = 5

    while num_of_attempts > 0:
        print(f"You have {num_of_attempts} remaining to guess the number.")

        try:
            guess = int(input("Make a guess: "))
            num_of_attempts -= 1  # Decrements the attempt immediately after entry

            if guess == the_number:
                print(f"You got it! The answer was {the_number}")
                break
            elif guess > the_number:
                print("Too high.")
            else:
                print("Too low.")

            if num_of_attempts == 0:
                print(f"You've run out of guesses. The number was {the_number}.")
            else:
                print("Guess again.")

        except ValueError:
            num_of_attempts -= 1  # Deducts a turn for typos to prevent infinite guess bugs
            print("Invalid input! You lost a turn. Try again with a number.")

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
guessing_game()
