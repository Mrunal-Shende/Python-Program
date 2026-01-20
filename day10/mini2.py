#create guess a number game where the user will give an input and you need to tell him whether the number is correct or not
#if the number is less or more, let him know so he can guess the number accordingly

# import random
# secret_number = random.randint(1, 10)
# print("Welcome to the Guess the Number Game!")
# print("I'm thinking of a number between 1 and 10.")
# while True:
#     guess = (input("Enter your guess: "))

import random
import time

def get_max_attempts(difficulty):
    if difficulty == 'easy':
        return 10
    elif difficulty == 'medium':
        return 7
    else:
        return 5

def play_game():
    secret_number = random.randint(1, 100)
    print("\n🎯 I'm thinking of a number between 1 and 100.")
    print("💡 Type 'q' anytime to quit.\n")

    difficulty = input("Choose difficulty (easy / medium / hard): ").lower()
    max_attempts = get_max_attempts(difficulty)
    attempts = 0
    start_time = time.time()

    while attempts < max_attempts:
        user_input = input(f"\nAttempt {attempts + 1} of {max_attempts}. Enter your guess: ")

        if user_input.lower() == 'q':
            print("🚪 You quit the game. Goodbye!")
            return

        if not user_input.isdigit():
            print("⚠️ Please enter a valid number or 'q' to quit.")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < secret_number:
            print("📉 Too low!", end=" ")
        elif guess > secret_number:
            print("📈 Too high!", end=" ")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            break

        # Smart hints
        difference = abs(secret_number - guess)
        if difference <= 5:
            print("🔥 Very close!")
        elif difference <= 10:
            print("✨ Getting warm.")
        else:
            print("❄️ Cold.")

    else:
        print(f"😢 Out of attempts! The number was {secret_number}.")

    total_time = int(time.time() - start_time)
    print(f"🕒 You took {total_time} seconds.")

# Main loop to play again
while True:
    play_game()
    again = input("\n🔁 Do you want to play again? (yes/no): ").lower()
    if again != 'yes':
        print("👋 Thanks for playing. See you next time!")
        break

    
    
