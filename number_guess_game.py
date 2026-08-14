import random

def guess_the_number():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("Welcome to the number guessing game!\nI am thinking of a number between 1 and 100")

    while True:
        try:
            user_guess = int(input("Take a guess: "))
            attempts += 1  # Track how many turns it takes

            # 1. ALWAYS check for the exact correct answer first
            if user_guess == secret_number:
                print(f"Hurray! You guessed it correctly in {attempts} attempts!")
                break  # Stops the loop and ends the game

            # 2. Check if they are within 10 numbers of the target
            elif abs(user_guess - secret_number) <= 10:
                print("You are super close! Try again.")

            # 3. If they aren't close, give them standard directional hints
            elif user_guess < secret_number:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")

        except ValueError:
            print("Enter a valid whole number.")

guess_the_number()
