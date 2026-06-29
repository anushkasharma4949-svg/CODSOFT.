import random

print("=" * 50)
print("       ROCK PAPER SCISSORS CHALLENGE")
print("=" * 50)

name = input("\nEnter your name: ")

quotes = [
    "🌟 Keep going! Every step counts.",
    "💪 Success comes from consistency.",
    "🚀 Believe in yourself and keep trying.",
    "🔥 Great things take time. Stay focused!",
    "😊 Winners never quit and quitters never win."
]

options = ["Rock", "Paper", "Scissors"]

while True:

    player_score = 0
    computer_score = 0
    match_history = []

    print("\n" + "*" * 15 + " NEW ROUND " + "*" * 15)
    print("This round consists of 5 matches.")

    for match in range(1, 6):

        print(f"\n---------- Match {match} ----------")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")

        # User Input Validation
        choice = input("Enter your choice (1/2/3): ")

        while choice not in ["1", "2", "3"]:
            print("❌ Invalid Input! Please enter 1, 2, or 3.")
            choice = input("Enter your choice (1/2/3): ")

        user_choice = options[int(choice) - 1]
        computer_choice = random.choice(options)

        print(f"\n{name}'s Choice :", user_choice)
        print("Computer Choice :", computer_choice)

        # Winner Logic
        if user_choice == computer_choice:
            print("🤝 It's a Tie!")
            print("✨ Keep trying! Success is closer than you think.")
            match_history.append("Tie")

        elif ((user_choice == "Rock" and computer_choice == "Scissors") or
              (user_choice == "Paper" and computer_choice == "Rock") or
              (user_choice == "Scissors" and computer_choice == "Paper")):

            print(f"🎉 {name} Wins This Match!")
            player_score += 1
            print(random.choice(quotes))
            match_history.append("Win")

        else:
            print("💻 Computer Wins This Match!")
            computer_score += 1
            print("🌈 Don't give up! Your next win could be just one move away.")
            match_history.append("Loss")

        # Current Score Board
        print("\n📊 Current Score Board")
        print(f"{name} : {player_score}")
        print(f"Computer : {computer_score}")

    # Round Summary
    print("\n" + "=" * 50)
    print("              ROUND RESULT")
    print("=" * 50)

    print(f"\n{name}'s Score : {player_score}")
    print(f"Computer Score : {computer_score}")

    # Match History
    print("\n📜 Match History")
    for i in range(len(match_history)):
        print(f"Match {i + 1} : {match_history[i]}")

    # Performance Rating
    print("\n🏅 Performance Rating")

    if player_score == 5:
        print("Master Player ⭐⭐⭐⭐⭐")
    elif player_score == 4:
        print("Excellent ⭐⭐⭐⭐")
    elif player_score == 3:
        print("Good ⭐⭐⭐")
    elif player_score == 2:
        print("Average ⭐⭐")
    elif player_score == 1:
        print("Beginner ⭐")
    else:
        print("Keep Practicing 💪")

    # Round Winner
    if player_score > computer_score:
        print(f"\n🏆 Congratulations {name}!")
        print("🎉 You Won This Round!")
        print("🌟 Keep up the great work!")

    elif computer_score > player_score:
        print("\n💻 Computer Won This Round!")
        print("💪 Don't be discouraged.")
        print("🌟 Every expert was once a beginner. Keep learning!")

    else:
        print("\n🤝 This Round is a Draw!")
        print("🚀 Keep practicing and come back stronger!")

    # Play Again Option
    play_again = input("\nDo you want to play another round? (y/n): ")

    if play_again.lower() != 'y':
        print("\n🌟 Thank you for playing!")
        print("Keep learning and keep growing! 🌟")
        break