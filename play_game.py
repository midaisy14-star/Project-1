import random

def play_game():
    print("\n🎯 Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 100.")

    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts}. Enter your guess: "))
        except ValueError:
            print("❌ Please enter a valid number!")
            continue

        attempts += 1

        if guess < number:
            print("📉 Too low!")
        elif guess > number:
            print("📈 Too high!")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            return

    print(f"\n💀 You lost! The correct number was {number}.")

while True:
    play_game()

    again = input("\n🔁 Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("👋 Thanks for playing!")
        break