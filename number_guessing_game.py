import random
import time

def number_guessing_game():
    print("===================================")
    print("      🎯 Welcome to the Game! 🎯")
    print("===================================")
    print("I’ve picked a number between 1 and 100.")
    print("Try to guess it — the fewer tries, the better!")
    print("-----------------------------------")

    secret_number = random.randint(1, 100)
    attempts = 0
    start_time = time.time()

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("🚫 Please guess a number between 1 and 100.")
                continue

            if guess < secret_number:
                print("📉 Too low! Try again.")
            elif guess > secret_number:
                print("📈 Too high! Try again.")
            else:
                end_time = time.time()
                print("\n🎉 Congratulations! You got it!")
                print(f"✅ The number was: {secret_number}")
                print(f"🧾 Total attempts: {attempts}")
                print(f"⏱️ Time taken: {round(end_time - start_time, 2)} seconds")
                break

        except ValueError:
            print("⚠️ Invalid input! Please enter a valid number.")

    print("-----------------------------------")
    print("Thanks for playing! 🙌")
    print("===================================")

if __name__ == "__main__":
    number_guessing_game()
